import sys
import os
import json
from pymongo import MongoClient

DATABASE_NAME   = "291db"
COLLECTION_NAME = "furniture"
BATCH_SIZE      = 100

PRICE_COLUMNS = {"price", "old_price"}
FURNITURE_COLUMNS = [
    "item_id",
    "name",
    "category",
    "price",
    "old_price",
    "sellable_online",
    "other_colors",
    "short_description",
    "designer",
    "depth",
    "height",
    "width",
]


def to_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_document(raw):
    doc = {}
    for field in FURNITURE_COLUMNS:
        value = raw.get(field)
        if value is None or value == "":
            doc[field] = None
        elif field in PRICE_COLUMNS:
            doc[field] = to_float(value)
        else:
            doc[field] = str(value)
    return doc


def stream_json_array(filename):
    with open(filename, encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("ERROR: Your JSON file must start with a list of items using square brackets [].")

    if len(data) == 0:
        raise ValueError("ERROR: Your JSON file contains no items. Please add at least one object to the list.")

    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(f"Item at index {i} is not a valid object: {str(item)[:80]}")
        yield item


def main():
    if len(sys.argv) != 3:
        print(f"ERROR: Expected 2 arguments, but got {len(sys.argv) - 1}.\nUsage: python load_json.py <json_file> <port>")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        port = int(sys.argv[2])
    except ValueError:
        print("Error: port must be an integer.")
        sys.exit(1)

    if not os.path.isfile(filename):
        print(f"Error: file '{filename}' not found.")
        sys.exit(1)

    try:
        documents = [normalize_document(raw) for raw in stream_json_array(filename)]
    except Exception as e:
        print(f"Error reading JSON file: {e}")
        sys.exit(1)

    client = MongoClient("localhost", port)
    collection = client[DATABASE_NAME][COLLECTION_NAME]

    try:
        collection.drop()

        for i in range(0, len(documents), BATCH_SIZE):
            collection.insert_many(documents[i:i + BATCH_SIZE])

        print(f"Loaded {len(documents)} documents into {DATABASE_NAME}.{COLLECTION_NAME}")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    finally:
        client.close()


if __name__ == "__main__":
    main()
