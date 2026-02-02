import csv
import sys
import os
from faker import Faker

DEFAULT_USER_COUNT = 5  # Default number of users to generate

def generate_csv_records(count, filename=None):
    """
    Generates a CSV file with fake user records (Name, Phone, Email).

    Args:
        count (int): Number of records to generate.
        filename (str, optional): The name of the output CSV file. 
                                  Defaults to 'records_<count>.csv'.
    """
    fake = Faker()
    if not filename:
        filename = f"records_{count}.csv"
    
    # Ensure the target directory exists
    os.makedirs(os.path.dirname(os.path.abspath(filename)) if os.path.dirname(filename) else '.', exist_ok=True)
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Name', 'Phone', 'Email'])
        for i in range(1, count + 1):
            writer.writerow([fake.name(), fake.phone_number(), fake.email()])

            if i % 10000 == 0 or i % max(1, count // 100) == 0:
                print(f"[+] Written {i} out of {count} records...")

    print(f"[+] CSV file created: {filename}")

if __name__ == "__main__":
    count = DEFAULT_USER_COUNT
    filename = None
    
    if len(sys.argv) > 1:
        try:
            count = int(sys.argv[1])
        except ValueError:
            print(f"Usage: python {sys.argv[0]} [count] [filename]")
            sys.exit(1)
            
    if len(sys.argv) > 2:
        filename = sys.argv[2]

    print(f"[+] Starting generation of {count} records...")
    generate_csv_records(count, filename)
    print("[+] Generation completed.")
