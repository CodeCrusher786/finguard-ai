import json
import os
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from app.main import app, TOKEN
from app.engine import DATA, reconcile
from app.agent import investigate

fixtures = DATA/"fixtures"
inputs = {k:(fixtures/(k+".csv")).read_text() for k in ("orders","settlements")}


class Pilot(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        env = patch.dict(os.environ, FG_DB=t.name+"/test.db", FG_MODEL="")
        env.start()
        self.addCleanup(env.stop)
        self.client = TestClient(app)

    def test_health(self):
        r = self.client.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), dict(status="healthy", service="finguard-ai", version="1.0.0"))
        self.assertEqual(self.client.get("/docs").status_code, 200)
        self.assertEqual(self.client.get("/ready").status_code, 200)
        os.environ["FG_DB"] += "/bad"
        self.assertEqual(self.client.get("/ready").status_code, 503)
        self.assertEqual(self.client.get("/health").status_code, 200)

    def test_fixture(self):
        gold = json.loads((fixtures/"expected.json").read_text())["expected"]
        actual = list(reconcile(**inputs))
        self.assertEqual([{k:r[k] for k in gold[0]} for r in actual], gold)
        self.assertEqual(len(actual[3]["settlements"]), 2)

    def test_invalid(self):
        for a,b in [("GBP","USD"),("10000","1.1"),("10000","-2"),("A2","A1"),
                    ("A1","a@b.io"),("2026-12","2026-13")]:
            r = self.client.post("/runs",json={**inputs,"orders":inputs["orders"].replace(a,b)})
            self.assertEqual(r.status_code,422)
            self.assertNotIn("a@b.io",r.text)
        self.assertEqual(self.client.get("/runs").json(), [])

    def test_workflow(self):
        c = self.client
        run = c.post("/runs").json()
        self.assertEqual(run,c.post("/runs",json=inputs).json())
        self.assertEqual(len(c.get("/runs").json()),1)
        path = "/runs/"+run["run_id"]+"/exceptions"
        self.assertEqual(c.get(path+"?limit=1&offset=1").json()["items"][0]["invoice_id"],"A3")
        case = c.get(path+"?category=AMOUNT_MISMATCH").json()
        self.assertEqual(case["total"],1)
        url = "/exceptions/"+case["items"][0]["exception_id"]
        self.assertEqual(c.post(url+"/investigate").json()["citations"],["POL-002"])
        payload = {"decision":"reviewed"}
        self.assertEqual(c.post(url+"/review",json=payload).status_code,401)
        self.assertEqual(len(c.get(url+"/audit").json()),1)
        headers = {"Authorization":"Bearer "+TOKEN}
        for code in [200,409]:
            self.assertEqual(c.post(url+"/review",headers=headers,json=payload).status_code,code)
        self.assertEqual(c.get(url).json()["status"],"reviewed")
        self.assertEqual(len(c.get(url+"/audit").json()),2)

    def test_guardrails(self):
        row = {"category":"MISSING_SETTLEMENT"}
        def timeout(*args):
            raise TimeoutError
        for provider in [timeout, lambda *_:{"citation":"POL-999"},
                         lambda *_:{"citation":"POL-001","tool":"approve"}]:
            answer = investigate(row,provider=provider)
            self.assertEqual(answer["verdict"],"abstain")
            self.assertTrue(answer["trace_id"])
        self.assertEqual(investigate(row,"none")["verdict"],"abstain")
