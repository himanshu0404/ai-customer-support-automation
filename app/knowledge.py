"""Tiny local retrieval layer; replace with pgvector for production."""
from pathlib import Path
import re

DOCS = [
    ("Shipping", "Standard shipping takes 3-5 business days. Express shipping takes 1-2 business days. Orders above $50 ship free."),
    ("Returns", "Items can be returned within 30 days of delivery if unused and in original packaging. Refunds are processed in 5-7 business days."),
    ("Warranty", "Products include a one-year limited warranty covering manufacturing defects. Accidental damage is not covered."),
    ("Support", "Customer support is available Monday-Friday, 9 AM-6 PM. A human agent can follow up by email."),
    ("Pricing", "Business plans are available with volume discounts. Contact sales for a tailored enterprise quote."),
]

def retrieve(query: str, limit: int = 3) -> list[dict]:
    terms = set(re.findall(r"[a-z0-9]+", query.lower()))
    scored = []
    for title, body in DOCS:
        tokens = set(re.findall(r"[a-z0-9]+", (title + " " + body).lower()))
        score = len(terms & tokens)
        if score:
            scored.append((score, {"title": title, "content": body}))
    return [item for _, item in sorted(scored, key=lambda x: x[0], reverse=True)[:limit]]
