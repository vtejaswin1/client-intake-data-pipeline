"""
Mocked LLM client — PROVIDED, DO NOT MODIFY.

Treat this as a third-party SDK you don't control (e.g. an OpenAI/Anthropic
client). It is intentionally unreliable in the same ways a real LLM API call
is unreliable in production:

- ~10% of calls raise TimeoutError.
- ~15% of calls return valid JSON wrapped in markdown code fences plus
  extra conversational text before/after it.
- ~10% of calls return truncated / invalid JSON.
- The rest return clean JSON.

Your job in src/lead_classifier.py is to build something that works
correctly despite this, not to fix or change this file.
"""
import json
import random


class LLMClient:
    def __init__(self, seed=None):
        self._rand = random.Random(seed)

    def classify(self, message: str) -> str:
        """Returns a raw string response, not guaranteed to be clean JSON."""
        roll = self._rand.random()
        category = self._infer_category(message)

        if roll < 0.10:
            raise TimeoutError("LLM request timed out")
        elif roll < 0.25:
            payload = json.dumps({"category": category, "confidence": 0.8})
            return (
                "Sure! Here's the classification:\n"
                f"```json\n{payload}\n```\n"
                "Let me know if you need anything else!"
            )
        elif roll < 0.35:
            # Truncated / invalid JSON
            return '{"category": "' + category
        else:
            confidence = round(self._rand.uniform(0.6, 0.99), 2)
            return json.dumps({"category": category, "confidence": confidence})

    def _infer_category(self, message: str) -> str:
        text = (message or "").lower()
        if "team" in text or "corporate" in text or "company" in text:
            return "Corporate Training"
        elif "course" in text or "ai tool" in text or "learn" in text:
            return "AI Tools Course"
        else:
            return "General Inquiry"
