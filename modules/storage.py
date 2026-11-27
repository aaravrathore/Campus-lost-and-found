"""Module 05 - CSV storage (Pratik Vishal).
Reads and writes lost/found records as lists of dictionaries."""
import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
FIELDS = ["id", "item_name", "category", "location", "date", "description", "contact", "status"]
FILES = {"lost": "lost_items.csv", "found": "found_items.csv"}


def _path(kind):
    return os.path.join(DATA_DIR, FILES[kind])


def load_records(kind):
    """Return all records of `kind` ('lost' or 'found') as a list of dicts."""
    path = _path(kind)
    if not os.path.exists(path):
        return []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except (OSError, csv.Error) as err:
        print(f"Could not read {path}: {err}")
        return []


def save_records(kind, records):
    """Overwrite the CSV file with the given list of dicts."""
    os.makedirs(DATA_DIR, exist_ok=True)
    try:
        with open(_path(kind), "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(records)
        return True
    except OSError as err:
        print(f"Could not save {kind} records: {err}")
        return False


def next_id(records):
    """Next numeric id (as a string) for a list of records."""
    ids = [int(r["id"]) for r in records if str(r.get("id", "")).isdigit()]
    return str(max(ids, default=0) + 1)
