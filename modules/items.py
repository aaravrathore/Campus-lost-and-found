"""Modules 02 & 03 - Add / View / Delete for lost items (Aarav Rathore)
and found items (Arya Mishra). Both share the same logic with kind='lost'|'found'."""
from datetime import datetime, date

from modules.storage import load_records, save_records, next_id

CATEGORIES = ["Electronics", "Books", "Clothing", "Accessories", "ID/Cards", "Keys", "Bags", "Other"]
REQUIRED = ["item_name", "category", "location", "date"]


def validate(data):
    """Return a list of error messages (empty list means the data is valid)."""
    errors = []
    for field in REQUIRED:
        if not str(data.get(field, "")).strip():
            errors.append(f"{field.replace('_', ' ').title()} is required.")
    if data.get("category") and data["category"] not in CATEGORIES:
        errors.append("Please choose a valid category.")
    d = str(data.get("date", "")).strip()
    if d:
        try:
            if datetime.strptime(d, "%Y-%m-%d").date() > date.today():
                errors.append("Date cannot be in the future.")
        except ValueError:
            errors.append("Date must be in YYYY-MM-DD format.")
    return errors


def add_item(kind, data):
    """Validate and save a new record. Returns (ok, errors_or_record)."""
    errors = validate(data)
    if errors:
        return False, errors
    records = load_records(kind)
    record = {
        "id": next_id(records),
        "item_name": data["item_name"].strip(),
        "category": data["category"],
        "location": data["location"].strip(),
        "date": data["date"].strip(),
        "description": data.get("description", "").strip(),
        "contact": data.get("contact", "").strip(),
        "status": "Open",
    }
    records.append(record)
    if not save_records(kind, records):
        return False, ["Could not write to the CSV file."]
    return True, record


def get_items(kind):
    return load_records(kind)


def delete_item(kind, item_id):
    """Delete a record by id. Returns True if something was removed."""
    records = load_records(kind)
    remaining = [r for r in records if r["id"] != str(item_id)]
    if len(remaining) == len(records):
        return False
    return save_records(kind, remaining)


def update_status(kind, item_id, status):
    """Change the status of a record (e.g. Open -> Claimed)."""
    records = load_records(kind)
    for r in records:
        if r["id"] == str(item_id):
            r["status"] = status
            return save_records(kind, records)
    return False


def search_items(kind, keyword="", category="", location="", date_from="", date_to=""):
    """Filter records by keyword (name/description), category, location and date range."""
    keyword, location = keyword.strip().lower(), location.strip().lower()
    results = []
    for r in load_records(kind):
        text = f"{r['item_name']} {r['description']}".lower()
        if keyword and keyword not in text:
            continue
        if category and r["category"] != category:
            continue
        if location and location not in r["location"].lower():
            continue
        if date_from and r["date"] < date_from:
            continue
        if date_to and r["date"] > date_to:
            continue
        results.append(r)
    return results
