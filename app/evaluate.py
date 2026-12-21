"""Small, reproducible synthetic regression suite. Run with python -m app.evaluate."""
import json
import math
import os
from statistics import median

from .engine import reconcile
from .agent import investigate

def examples():
    oh = "invoice_id,invoice_date,currency,expected_amount_minor\n"
    sh = "settlement_id,invoice_id,settled_at,currency,settled_amount_minor\n"
    for i in range(12):
        amount = 10000 + i
        order = oh + f"INV{i},2026-12-01,GBP,{amount}\n"
        def payment(n, delta=0):
            return f"S{n},INV{i},2026-12-02T00:00:00Z,GBP,{amount+delta}\n"
        difference = (i+1)*(-1)**i
        for orders,rows,cat,delta,key in [
            (order,"","MISSING_SETTLEMENT",None,"POL-001"),
            (order,payment(1,difference),"AMOUNT_MISMATCH",difference,"POL-002"),
            (order,payment(1)+payment(2),"DUPLICATE_SETTLEMENT",None,"POL-003"),
            (oh,payment(1),"UNEXPECTED_SETTLEMENT",None,"POL-004"),
            (order,payment(1),"MATCH",0,None)]:
            row, = reconcile(orders,sh+rows)
            yield ("dev" if i<4 else "holdout"), row, cat, delta, key


def evaluate(method, split):
    rows = []
    for group,row,cat,delta,key in examples():
        if group != split:
            continue
        answer = investigate(row,method)
        correct = row["category"]==cat and row["delta_minor"]==delta
        expected = [key] if key else []
        rows.append(dict(id=row["invoice_id"], category=cat, exact=correct,
                         hit=key in answer["retrieved"] if key else None,
                         correct=correct and answer["citations"]==expected,
                         valid=not answer["citations"] or answer["citations"]==expected,
                         abstain=answer["verdict"]=="abstain", ms=answer["latency_ms"]))
    times = sorted(r["ms"] for r in rows)
    summary = dict(split=split, method=method, n=len(rows), p50_ms=median(times),
                   p95_ms=times[math.ceil(.95*len(times))-1],
                   eligible=sum(r["hit"] is not None for r in rows),
                   **{k:sum(bool(r[k]) for r in rows) for k in
                      ("exact","hit","correct","valid","abstain")})
    return dict(summary=summary, rows=rows)


if __name__ == "__main__":
    os.environ.pop("FG_MODEL",None)
    reports = [evaluate(method, group) for group in ["dev","holdout"]
               for method in ["none","lexical","cosine"]]
    print(json.dumps(reports,indent=2))
    if any(x["summary"]["correct"]!=x["summary"]["n"] for x in reports
           if x["summary"]["method"]!="none"):
        raise SystemExit(1)
