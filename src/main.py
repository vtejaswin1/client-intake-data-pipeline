"""
Entry point. Reads data/leads_raw.csv, cleans it, classifies each lead,
sends a mock notification, writes data/leads_processed.csv, and prints
a summary.

Run with: python -m src.main
"""
import random

from src.data_cleaning import clean_enrollments
from src.lead_router import process_leads, summarize
from src.notifier import send_batch
from src.llm_client import LLMClient


def mock_send_email(email: str) -> bool:
    return random.random() > 0.15  # ~85% success rate, simulates a flaky API


def main():
    with open("data/leads_raw.csv") as f:
        raw_lines = f.readlines()

    leads = clean_enrollments(raw_lines)
    print(f"Cleaned {len(leads)} leads from {len(raw_lines)} raw lines.")

    client = LLMClient(seed=42)
    results = process_leads(leads, client)

    summary = summarize(results)
    print("Category breakdown:", summary)

    notify_result = send_batch(leads, mock_send_email)
    print(f"Notifications: {notify_result['sent']} sent, {len(notify_result['failed'])} failed.")


if __name__ == "__main__":
    main()
