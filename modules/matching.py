"""Module 04 - Weighted matching algorithm (Siddhi Soni).
Match Score = Category*0.40 + Location*0.35 + Keyword*0.25   (not machine learning)"""
import re

from modules.storage import load_records

W_CATEGORY, W_LOCATION, W_KEYWORD = 0.40, 0.35, 0.25
THRESHOLD = 0.60
STOP_WORDS = {"a", "an", "the", "of", "and", "in", "on", "at", "with", "my", "is", "near", "floor"}


def tokens(text):
    """Lower-case words of a text without stop words."""
    return {w for w in re.findall(r"[a-z0-9]+", (text or "").lower()) if w not in STOP_WORDS}


def category_score(lost, found):
    return 1.0 if lost["category"] == found["category"] else 0.0


def location_score(lost, found):
    a, b = lost["location"].strip().lower(), found["location"].strip().lower()
    if not a or not b:
        return 0.0
    if a == b or a in b or b in a:
        return 1.0
    return 0.5 if tokens(a) & tokens(b) else 0.0


def keyword_score(lost, found):
    a = tokens(lost["item_name"] + " " + lost["description"])
    b = tokens(found["item_name"] + " " + found["description"])
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


def match_score(lost, found):
    """Return the weighted score (0..1) between a lost and a found record."""
    return round(
        category_score(lost, found) * W_CATEGORY
        + location_score(lost, found) * W_LOCATION
        + keyword_score(lost, found) * W_KEYWORD,
        2,
    )


def find_matches(threshold=THRESHOLD):
    """Compare every open lost item with every open found item.
    Returns a list of dicts sorted by score (highest first)."""
    lost_items = [r for r in load_records("lost") if r["status"] != "Claimed"]
    found_items = [r for r in load_records("found") if r["status"] != "Claimed"]
    matches = []
    for lost in lost_items:
        for found in found_items:
            score = match_score(lost, found)
            if score >= threshold:
                matches.append({"lost": lost, "found": found, "score": score})
    matches.sort(key=lambda m: m["score"], reverse=True)
    return matches
