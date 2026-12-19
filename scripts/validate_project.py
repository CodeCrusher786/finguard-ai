"""Validate the repository's seed data and project metadata, not the application."""
from pathlib import Path
import csv
import json

root = Path(__file__).resolve().parents[1]
tickets = json.loads((root / "project/backlog.json").read_text())
ids = [t["id"] for t in tickets]
assert len(tickets) == 30 and len(set(ids)) == len(ids), "Expected 30 unique tickets"
seen = set()
for t in tickets:
    assert all(t.get(k) for k in ("id", "title", "sprint", "business_goal", "deliverable", "acceptance", "interview_drill")), t
    assert all(d in seen for d in t["depends_on"]), f"Invalid dependency order: {t['id']}"
    assert t["estimate_hours"] > 0
    assert t["status"] in {"backlog","ready"}
    seen.add(t["id"])
assert [t["id"] for t in tickets if t["status"] == "ready"] == ["FDE-001"]

def read_csv(name):
    with (root / "data/fixtures" / name).open(newline="") as stream:
        return list(csv.DictReader(stream))
orders = read_csv("orders.csv")
settlements = read_csv("settlements.csv")
expected = json.loads((root / "data/fixtures/expected.json").read_text())["expected"]
assert len({r["invoice_id"] for r in orders}) == len(orders)
assert len({r["settlement_id"] for r in settlements}) == len(settlements)
assert all(r["currency"] == "GBP" and int(r["expected_amount_minor"]) > 0 for r in orders)
assert all(r["currency"] == "GBP" and int(r["settled_amount_minor"]) > 0 for r in settlements)
assert {r["invoice_id"] for r in expected} == {r["invoice_id"] for r in orders + settlements}
assert {r["category"] for r in expected} == {"MATCH","AMOUNT_MISMATCH","MISSING_SETTLEMENT","DUPLICATE_SETTLEMENT","UNEXPECTED_SETTLEMENT"}
required = ["README.md", "docs/product/charter.md", "docs/product/requirements.md", "docs/engineering/design.md", "docs/quality/test-plan.md", "docs/operations/release-runbook.md", "project/BOARD.md", "project/FDE-001.md", ".github/PULL_REQUEST_TEMPLATE.md"]
assert all((root / p).is_file() for p in required)
print(f"PASS: {len(tickets)} tickets, dependency order, {len(orders)} order rows, {len(settlements)} settlement rows, {len(expected)} expected classifications, and core documents.")
print("This validates project assets only; application correctness has not been tested.")
