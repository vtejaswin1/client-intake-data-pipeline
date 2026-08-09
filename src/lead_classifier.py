
import json



"""
TODO: Implement classify_lead().
"""
from src.llm_client import LLMClient

VALID_CATEGORIES = {"AI Tools Course", "Corporate Training", "General Inquiry"}


def classify_lead(message: str, client: LLMClient) -> dict:
    """
    Call client.classify(message) and return a dict:
        {"category": <one of VALID_CATEGORIES>, "confidence": <float 0-1>}

    client.classify() is unreliable by design:
    - It may raise TimeoutError.
    - It may return a JSON string wrapped in markdown fences and/or
      surrounded by extra prose before/after the JSON block.
    - It may return truncated / invalid JSON.

    Your implementation must:
    - Extract valid JSON from whatever shape the response takes.
    - Retry once (i.e. at most 2 total attempts) on TimeoutError or on
      unparseable/invalid output.
    - Never raise an exception to the caller under any circumstance.
    - On repeated failure after the retry, fall back to:
        {"category": "General Inquiry", "confidence": 0.0}
    - Validate that the returned category is one of VALID_CATEGORIES;
      if not, treat it as a failure too.
    """
    #raise NotImplementedError("Implement classify_lead")
    
    fallback = {
        "category": "Normal Inquiry",
        "confidence": 0.0,
    }

    for attempt in range(2):
        try:
            raw_response = client.classify(message)
            start = raw_response.find("{")
            end= raw_response.rfind("}")
            if start == -1 or end == -1 or end < start:
                continue
            json_text = raw_response[start:end + 1]
            parsed = json.loads(json_text)
            category = parsed.get("category")
            confidence = parsed.get("confidence")

            if category not in VALID_CATEGORIES:
                continue
            if not isinstance(confidence, (int, float)):
                continue
            if not 0 <= confidence <= 1:
                continue

            return{
                "category": category, "confidence": float(confidence),
            }
        except Exception:
            continue
    return fallback
