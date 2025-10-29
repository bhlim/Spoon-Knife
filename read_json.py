#!/usr/bin/env python3
"""
Program to read an object from a JSON file using json.load()
"""

import json
import sys


def read_json_file(filename):
    """
    Read and parse a JSON file.

    Args:
        filename (str): Path to the JSON file

    Returns:
        dict: Parsed JSON object
    """
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in '{filename}': {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def main():
    # Default filename or accept from command line
    filename = sys.argv[1] if len(sys.argv) > 1 else 'sample_data.json'

    print(f"Reading JSON data from '{filename}'...\n")

    # Read the JSON file
    data = read_json_file(filename)

    # Display the loaded data
    print("Successfully loaded JSON object:")
    print(json.dumps(data, indent=2))

    # Example: Access specific fields
    print("\n--- Accessing specific fields ---")
    if 'name' in data:
        print(f"Name: {data['name']}")
    if 'age' in data:
        print(f"Age: {data['age']}")
    if 'address' in data:
        print(f"City: {data['address']['city']}")
    if 'hobbies' in data:
        print(f"Hobbies: {', '.join(data['hobbies'])}")


if __name__ == "__main__":
    main()
