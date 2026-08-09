"""
This module has at least 5 bugs. Find them and fix them -- and make sure
your fixes are actually correct, not just "doesn't crash on the sample data."

Don't just patch symptoms. Think about what happens with a larger, messier,
real-world batch of leads.
"""
import csv
import os
import tempfile

from src.lead_classifier import classify_lead


def process_leads(leads, client, log_path="data/leads_processed.csv"):
    results = []

    if not isinstance(leads, list):
        leads = []

    for lead in leads:
        if not isinstance(lead, dict):
            continue

        message = lead.get("message", "")
        classification = classify_lead(message, client)

        if not isinstance(classification, dict):
            classification = {
                "category": "General Inquiry",
                "confidence": 0.0,
            }

        row = [
            lead.get("name", ""),
            lead.get("email", ""),
            lead.get("role", ""),
            classification.get("category", "General Inquiry"),
            classification.get("confidence", 0.0),
        ]

        results.append(row)

    log_directory = os.path.dirname(log_path) or "."
    temp_path = None

    try:
        os.makedirs(log_directory, exist_ok=True)

        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            delete=False,
            dir=log_directory,
        ) as log:
            temp_path = log.name
            writer = csv.writer(log)

            writer.writerow(
                ["name", "email", "role", "category", "confidence"]
            )
            writer.writerows(results)

        os.replace(temp_path, log_path)

    except OSError:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    return results


def summarize(results):
    counts = {}

    if not isinstance(results, list):
        return counts

    for row in results:
        if not isinstance(row, (list, tuple)) or len(row) < 4:
            continue

        category = row[3]

        if not isinstance(category, str) or not category.strip():
            category = "General Inquiry"
        else:
            category = category.strip()

        counts[category] = counts.get(category, 0) + 1

    return counts