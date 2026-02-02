import sys
from faker import Faker
import xml.etree.ElementTree as ET

DEFAULT_USER_COUNT = 50  # Default number of users to generate

def generate_xml_records(count):
    """
    Generates an XML file with fake user records (Name, Phone, Email).

    Args:
        count (int): Number of records to generate.
    """
    fake = Faker()
    root = ET.Element("Users")
    for _ in range(count):
        user = ET.SubElement(root, "User")
        ET.SubElement(user, "Name").text = fake.name()
        ET.SubElement(user, "Phone").text = fake.phone_number()
        ET.SubElement(user, "Email").text = fake.email()

    tree = ET.ElementTree(root)
    filename = f"records_{count}.xml"
    tree.write(filename, encoding="utf-8", xml_declaration=True)
    print(f"[+] XML file created: {filename}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            count = int(sys.argv[1])
        except ValueError:
            count = DEFAULT_USER_COUNT
    else:
        count = DEFAULT_USER_COUNT
    generate_xml_records(count)
