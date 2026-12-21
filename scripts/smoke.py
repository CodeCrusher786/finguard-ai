"""Two real server lifecycles over a temporary database."""
import os
import secrets
import subprocess
import sys
import tempfile
import time
import httpx

key = secrets.token_hex(24)
with tempfile.TemporaryDirectory() as tmp, httpx.Client(
        base_url="http://127.0.0.1:18743", trust_env=False) as c:
    env = dict(os.environ, FG_DB=tmp+"/pilot.db", FG_REVIEW_TOKEN=key, FG_MODEL="")
    for attempt in range(2):
        with subprocess.Popen([sys.executable,"-m","uvicorn","app.main:app","--port","18743"],
                              env=env,stdout=subprocess.DEVNULL) as proc:
            try:
                for _ in range(100):
                    if proc.poll() is not None:
                        raise RuntimeError("startup failed")
                    try:
                        c.get("/ready").raise_for_status()
                        break
                    except httpx.ConnectError:
                        time.sleep(.1)
                else:
                    raise RuntimeError("readiness timed out")
                print(c.get("/health").raise_for_status().text)
                assert "Settlement review" in c.get("/").text
                rid = c.post("/runs").raise_for_status().json()["run_id"]
                path = "/exceptions/"+rid+"-A4"
                if attempt == 0:
                    assert c.post(path+"/investigate").json()["citations"] == ["POL-003"]
                    c.post(path+"/review",json={"decision":"escalated"},
                           headers={"Authorization":"Bearer "+key}).raise_for_status()
                assert c.get(path).json()["status"] == "escalated"
                assert len(c.get(path+"/audit").json()) == 2
            finally:
                proc.terminate()
                proc.wait(timeout=10)
    print("Live HTTP and restart passed")
