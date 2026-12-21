"""Bounded retrieval, policy selection and verification. No write capabilities."""
import hashlib
import json
import math
import os
import re
import time
import uuid
from collections import Counter

import httpx

from .engine import DATA

POLICY = (DATA / "policies/approved-policies.md").read_text()
VERSION = hashlib.sha256(POLICY.encode()).hexdigest()[:12]
DOCS = {block[:7]: block.strip() for block in POLICY.split("## ")[1:]}
ALLOWED = {
    "MISSING_SETTLEMENT": "POL-001", "AMOUNT_MISMATCH": "POL-002",
    "DUPLICATE_SETTLEMENT": "POL-003", "UNEXPECTED_SETTLEMENT": "POL-004",
}
ACTIONS = {
    "POL-001": "Verify the settlement window and source completeness.",
    "POL-002": "Check the discrepancy against the original fee and refund records.",
    "POL-003": "Keep every settlement quarantined for analyst review.",
    "POL-004": "Verify whether the order export covers this settlement.",
}


def vector(text):
    return Counter(re.findall("[a-z]+", text.lower()))


def retrieve(category, method="cosine"):
    query = vector(category.replace("MISMATCH", "DISCREPANCY"))
    def score(key):
        doc = vector(DOCS[key].splitlines()[0])
        dot = sum(n * doc[t] for t, n in query.items())
        if method == "lexical":
            return dot
        return dot / math.sqrt(max(1, sum(x*x for x in doc.values()) *
                                    sum(x*x for x in query.values())))
    if method == "none":
        return []
    return [k for k in sorted(DOCS, key=score, reverse=True) if score(k)][:2]


def select(category, keys):
    model = os.getenv("FG_MODEL")
    if not model:
        return {"citation": keys[0]}
    # Only the category and reviewed headings cross the local model boundary.
    prompt = json.dumps([category, [DOCS[k].splitlines()[0] for k in keys]])
    payload = {"model": model, "stream": False, "format": "json",
               "options": {"temperature": 0, "num_predict": 50},
               "prompt": 'Select relevant policy. Return {"citation":"POL-xxx"} only. '+prompt}
    with httpx.Client(timeout=8, trust_env=False) as client:
        response = client.post("http://127.0.0.1:11434/api/generate", json=payload)
        return json.loads(response.raise_for_status().json()["response"])


def investigate(row, method="cosine", provider=select):
    start = time.perf_counter()
    cat = row["category"]
    result = dict(trace_id=uuid.uuid4().hex, verdict="abstain", citations=[],
                  policy_version=VERSION, prompt_version="select-v1",
                  provider=os.getenv("FG_MODEL") or "offline-ranker", attempts=0)
    keys = retrieve(cat, method)
    result["retrieved"] = keys
    if keys and cat in ALLOWED:
        for attempt in range(2):
            result["attempts"] += 1
            try:
                answer = provider(cat, keys)
                if answer == {"citation": ALLOWED[cat]} and ALLOWED[cat] in keys:
                    key = ALLOWED[cat]
                    result.update(verdict="draft", citations=[key], policy=DOCS[key],
                                  next_step=ACTIONS[key])
                break
            except (httpx.TimeoutException, TimeoutError):
                continue
            except (ValueError, KeyError, TypeError, httpx.HTTPError):
                break
    result["latency_ms"] = round((time.perf_counter()-start)*1000, 4)
    return result
