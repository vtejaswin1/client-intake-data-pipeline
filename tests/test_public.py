"""
Public sanity-check tests. Passing these does NOT mean your submission is
complete or correct -- it just means the basic happy path works. Think
about what these tests don't cover.
"""
from src.data_cleaning import clean_enrollments
from src.notifier import send_batch


def test_clean_enrollments_basic():
    raw = [
        "  Jordan Lee , jordan@email.com, Product Manager , Interested in the AI course \n",
        "\n",
        "bad row,only two fields\n",
        "PRIYA MALHOTRA,priya@email.com,Marketing Lead,Looking for corporate training\n",
    ]
    cleaned = clean_enrollments(raw)
    assert len(cleaned) == 2
    assert cleaned[0]["name"] == "Jordan Lee"
    assert cleaned[0]["email"] == "jordan@email.com"
    assert cleaned[1]["name"] == "Priya Malhotra"


def test_clean_enrollments_skips_empty_name():
    raw = ["  ,missing@email.com,Analyst,Message with no name\n"]
    cleaned = clean_enrollments(raw)
    assert cleaned == []


def test_send_batch_all_succeed():
    leads = [{"email": f"user{i}@test.com"} for i in range(5)]
    result = send_batch(leads, send_fn=lambda email: True)
    assert result["sent"] == 5
    assert result["failed"] == []


def test_send_batch_handles_permanent_failure():
    leads = [{"email": "always-fails@test.com"}]
    result = send_batch(leads, send_fn=lambda email: False, max_retries=1)
    assert result["sent"] == 0
    assert result["failed"] == ["always-fails@test.com"]
