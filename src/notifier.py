"""
TODO: Implement send_batch().
"""
import time
from collections import deque

def send_batch(leads: list[dict], send_fn, max_per_second: int = 5, max_retries: int = 2) -> dict:
    """
    leads: list of dicts, each with at least an "email" key.
    send_fn: called as send_fn(email) -> bool (True = success). Provided by
             the caller/tests -- may be slow or intermittently fail. Don't
             assume anything about its internals.

    Must:
    - Never call send_fn more than max_per_second times within any
      rolling 1-second window.
    - Retry a failed send up to max_retries additional attempts before
      giving up on that email.
    - Return {"sent": <int>, "failed": [<email>, ...]}
      where "sent" counts emails that eventually succeeded, and "failed"
      lists emails that never succeeded after all retries.
    """
    #raise NotImplementedError("Implement send_batch")
    
    sent_count =0
    failed_emails = []
    

    if not isinstance(max_per_second, int) or max_per_second <= 0:
        max_per_second = 1
    if not isinstance(max_retries, int) or max_retries < 0:
        max_retries = 0

    call_times = deque()

    if not isinstance(leads, list):
        leads = []

    for lead in leads:
        if not isinstance(lead, dict):
            continue
        email = lead.get("email")

        if not isinstance(email, str) or not email.strip():
            continue
        email = email.strip()
        succeeded = False

        for _ in range(max_retries + 1):
            while True:
                current_time = time.monotonic()

                while (call_times and current_time - call_times[0] >= 1.0):
                    call_times.popleft()
                if len(call_times) < max_per_second:
                    break
                wait_time = 1.0-(current_time - call_times[0])
                if wait_time > 0:
                    time.sleep(wait_time)

            call_times.append(time.monotonic())
            try:
                if send_fn(email) is True:
                    succeeded = True
                    break
            except Exception:
                pass
        if succeeded:
            sent_count+=1

        else:
            failed_emails.append(email)
    return{
        "sent": sent_count,
        "failed": failed_emails,
    }
          
