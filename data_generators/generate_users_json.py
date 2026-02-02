import json
import sys
from faker import Faker

DEFAULT_USER_COUNT = 50  # Default number of users to generate

def generate_json_records(count):
    """
    Generates a JSON file with fake user records (Name, Phone, Email).

    Args:
        count (int): Number of records to generate.
    """
    fake = Faker()
    data = [{"Name": fake.name(), "Phone": fake.phone_number(), "Email": fake.email()} for _ in range(count)]
    filename = f"records_{count}.json"
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"[+] JSON file created: {filename}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        try:
            count = int(sys.argv[1])
        except ValueError:
            count = DEFAULT_USER_COUNT
    else:
        count = DEFAULT_USER_COUNT
    generate_json_records(count)
