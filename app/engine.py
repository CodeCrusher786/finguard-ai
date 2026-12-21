"""Exact GBP reconciliation. No model participates in classification."""
import csv
import io
import re
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
HEADERS = {
    "orders": "invoice_id,invoice_date,currency,expected_amount_minor",
    "settlements": "settlement_id,invoice_id,settled_at,currency,settled_amount_minor",
}


def parse(name, raw):
    reader = csv.reader(io.StringIO(raw.removeprefix("\ufeff")), strict=True)
    fields = HEADERS[name].split(",")
    if next(reader, None) != fields:
        raise ValueError(f"{name}: wrong header, expected {HEADERS[name]}")
    seen = set()
    for n, row in enumerate(reader, 2):
        prefix = f"{name} row {n}: "
        if n > 10001 or len(row) != len(fields):
            raise ValueError(prefix + "limit or field count exceeded")
        item = dict(zip(fields, row))
        for key in fields:
            if key.endswith("_id") and not re.fullmatch("[A-Za-z0-9_-]{1,40}", item[key]):
                raise ValueError(prefix + "invalid identifier")
        if row[0] in seen:
            raise ValueError(prefix + "duplicate primary identifier")
        seen.add(row[0])
        if row[-2] != "GBP" or not re.fullmatch("[1-9][0-9]{0,14}", row[-1]):
            raise ValueError(prefix + "expected GBP and positive integer minor units")
        try:
            if name == "orders":
                assert_date = date.fromisoformat(row[-3])
                if assert_date.isoformat() != row[-3]:
                    raise ValueError
            elif "T" not in row[-3] or datetime.fromisoformat(row[-3]).tzinfo is None:
                raise ValueError
        except ValueError:
            raise ValueError(prefix + "invalid date or timestamp") from None
        item[fields[-1]] = int(row[-1])
        yield item


def reconcile(orders, settlements):
    invoices = {r["invoice_id"]: r for r in parse("orders", orders)}
    paid = defaultdict(list)
    for entry in parse("settlements", settlements):
        paid[entry["invoice_id"]].append(entry)
    if not invoices and not paid:
        raise ValueError("empty dataset")
    for key in sorted(invoices.keys() | paid.keys()):
        order, rows = invoices.get(key), paid.get(key, [])
        delta = None
        if len(rows) > 1:
            category = "DUPLICATE_SETTLEMENT"
        elif not order:
            category = "UNEXPECTED_SETTLEMENT"
        elif not rows:
            category = "MISSING_SETTLEMENT"
        else:
            delta = rows[0]["settled_amount_minor"] - order["expected_amount_minor"]
            category = "AMOUNT_MISMATCH" if delta else "MATCH"
        yield dict(invoice_id=key, category=category, delta_minor=delta,
                   order=order, settlements=rows)
