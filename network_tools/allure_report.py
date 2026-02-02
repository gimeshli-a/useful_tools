import json
import os
from datetime import datetime

results_dir = "allure-results"
output_file = "report.txt"


def format_timestamp(ms):
    """Converts milliseconds to a formatted UTC timestamp string."""
    return datetime.utcfromtimestamp(ms / 1000).strftime('%Y-%m-%d %H:%M:%S')


def format_duration(start, stop):
    """Calculates duration in seconds between start and stop timestamps."""
    return f"{(stop - start) / 1000:.2f} seconds"


def process_steps(steps, indent=0):
    """
    Recursively processes Allure report steps.

    Args:
        steps (list): List of steps from Allure JSON.
        indent (int): Current indentation level for formatting.

    Returns:
        list: Formatted strings representing the steps.
    """
    result = []
    for step in steps:
        step_name = step.get("name", "Unnamed Step")
        step_status = step.get("status", "Unknown")
        step_start = step.get("start", 0)
        step_stop = step.get("stop", 0)
        duration = format_duration(step_start, step_stop)
        result.append(f"{'  ' * indent}• Step: {step_name}")
        result.append(f"{'  ' * indent}  Status: {step_status}")
        result.append(f"{'  ' * indent}  Duration: {duration}")
        if "steps" in step:
            result.extend(process_steps(step["steps"], indent + 1))
    return result


def process_attachments(attachment_files, results_dir):
    """
    Processes Allure report attachments.

    Args:
        attachment_files (list): List of attachment filenames.
        results_dir (str): Directory containing the results.

    Returns:
        list: Formatted strings representing the attachments.
    """
    attachments = []
    for filename in attachment_files:
        file_path = os.path.join(results_dir, filename)
        if os.path.getsize(file_path) == 0:
            attachments.append(f"• Attachment {filename}: Skipped (empty file)")
            continue
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                attachment_name = data.get("name", "Unknown Attachment")
                attachment_type = data.get("type", "Unknown Type")
                source = data.get("source", "No source")
                attachments.append(f"• Attachment: {attachment_name}")
                attachments.append(f"  Type: {attachment_type}")
                attachments.append(f"  Source: {source}")
                if attachment_type.startswith("text/"):
                    source_path = os.path.join(results_dir, source)
                    try:
                        with open(source_path, "r", encoding="utf-8") as sf:
                            content = sf.read().strip()
                            attachments.append(f"  Content: {content if content else 'Empty'}")
                    except Exception as e:
                        attachments.append(f"  Content: Failed to read ({str(e)})")
                else:
                    attachments.append(f"  Content: Non-text attachment")
        except json.JSONDecodeError as e:
            attachments.append(f"• Attachment {filename}: Invalid JSON - {str(e)}")
        except Exception as e:
            attachments.append(f"• Attachment {filename}: Error - {str(e)}")
    return attachments


if not os.path.exists(results_dir):
    print(f"Directory {results_dir} does not exist.")
    with open(output_file, "w", encoding="utf-8") as txt_file:
        txt_file.write(f"Error: Directory {results_dir} does not exist.\n")
    exit(1)

json_files = [f for f in os.listdir(results_dir) if f.endswith("-result.json")]
attachment_files = [f for f in os.listdir(results_dir) if f.endswith("-attachment.json")]

if not json_files:
    print(f"No result JSON files found in {results_dir}.")
    with open(output_file, "w", encoding="utf-8") as txt_file:
        txt_file.write(f"No result JSON files found in {results_dir}.\n")
    exit(0)

print(f"Found {len(json_files)} result JSON files in {results_dir}.")
with open(output_file, "w", encoding="utf-8") as txt_file:
    txt_file.write("=== Test Execution Report ===\n")
    txt_file.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    txt_file.write(f"Results Directory: {results_dir}\n")
    txt_file.write("=" * 50 + "\n\n")

    for idx, filename in enumerate(json_files, 1):
        file_path = os.path.join(results_dir, filename)
        print(f"Processing file: {filename}")
        if os.path.getsize(file_path) == 0:
            print(f"Skipping empty file: {filename}")
            txt_file.write(f"Test {idx}: Skipped (empty file: {filename})\n\n")
            continue
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                test_name = data.get("name", "Unknown Test")
                status = data.get("status", "Unknown Status")
                start = data.get("start", 0)
                stop = data.get("stop", 0)
                description = data.get("description", "No description")
                parameters = data.get("parameters", [])
                labels = data.get("labels", [])
                status_details = data.get("statusDetails", {})
                steps = data.get("steps", [])

                txt_file.write(f"Test Case {idx}: {test_name}\n")
                txt_file.write("-" * 40 + "\n")
                txt_file.write(f"Status: {status}\n")
                txt_file.write(f"Start Time: {format_timestamp(start)}\n")
                txt_file.write(f"Duration: {format_duration(start, stop)}\n")
                txt_file.write(f"Description: {description}\n")

                if parameters:
                    txt_file.write("\nParameters:\n")
                    for param in parameters:
                        txt_file.write(f"  • {param.get('name')}: {param.get('value')}\n")

                if labels:
                    txt_file.write("\nLabels:\n")
                    for label in labels:
                        txt_file.write(f"  • {label.get('name')}: {label.get('value')}\n")

                if steps:
                    txt_file.write("\nExecution Steps:\n")
                    txt_file.write("\n".join(process_steps(steps)) + "\n")

                if status_details.get("message") or status_details.get("trace"):
                    txt_file.write("\nStatus Details:\n")
                    if status_details.get("message"):
                        txt_file.write(f"  • Message: {status_details.get('message')}\n")
                    if status_details.get("trace"):
                        txt_file.write(f"  • Trace: {status_details.get('trace')}\n")

                txt_file.write("\n" + "=" * 50 + "\n\n")
        except json.JSONDecodeError as e:
            print(f"Error reading {filename}: Invalid JSON - {str(e)}")
            txt_file.write(f"Test {idx}: Error reading {filename}: Invalid JSON - {str(e)}\n\n")
        except Exception as e:
            print(f"Error reading {filename}: {str(e)}")
            txt_file.write(f"Test {idx}: Error reading {filename}: {str(e)}\n\n")

    if attachment_files:
        txt_file.write("=== Attachments ===\n")
        txt_file.write("\n".join(process_attachments(attachment_files, results_dir)) + "\n")
        txt_file.write("=" * 50 + "\n\n")

    txt_file.write("=== Summary ===\n")
    txt_file.write(f"Total Tests Processed: {len(json_files)}\n")
    txt_file.write(f"Total Attachments Processed: {len(attachment_files)}\n")
    txt_file.write(f"Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    txt_file.write("=" * 50 + "\n")

print(f"Report generated at: {output_file}")