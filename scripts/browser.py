"""Launch an isolated lab, exercise its UI, restart and verify its database."""
import os
import secrets
import subprocess
import sys
import tempfile
import time
from urllib.request import urlopen
from contextlib import contextmanager
from playwright.sync_api import sync_playwright, expect

url = "http://127.0.0.1:18742"
token = secrets.token_hex(16)


@contextmanager
def serve(tmp):
    env = dict(os.environ, FG_DB=tmp+"/test.db", FG_REVIEW_TOKEN=token, FG_MODEL="")
    with subprocess.Popen([sys.executable,"-m","uvicorn","app.main:app","--port","18742"],
                          env=env, stdout=subprocess.DEVNULL) as proc:
        try:
            for _ in range(100):
                if proc.poll() is not None:
                    raise RuntimeError("startup failed")
                try:
                    with urlopen(url+"/ready",timeout=1):
                        break
                except OSError:
                    time.sleep(.1)
            else:
                raise RuntimeError("server unavailable")
            yield
        finally:
            proc.terminate()
            proc.wait(timeout=10)


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
    page = browser.new_page()
    page.set_default_timeout(5000)
    errors = []
    page.on("pageerror",lambda exc: errors.append(str(exc)))
    with serve(tmp):
        page.goto(url)
        expect(page.locator(".case")).to_have_count(4)
        page.click("summary")
        for name in ("orders","settlements"):
            page.set_input_files("#"+name,"data/fixtures/"+name+".csv")
        page.click("#load")
        expect(page.locator("#orders")).to_be_hidden()
        page.select_option("#filter","DUPLICATE_SETTLEMENT")
        expect(page.locator("#casebox")).to_contain_text("S4")
        page.click("#draft")
        expect(page.locator("#guide")).to_contain_text("POL-003")
        page.click("#escalated")
        expect(page.locator("#error")).to_contain_text("token")
        page.fill("#token",token)
        page.click("#escalated")
        expect(page.locator("#casebox")).to_contain_text("pilot-analyst")
    with serve(tmp):
        page.set_viewport_size({"width":375,"height":812})
        page.goto(url)
        page.select_option("#filter","DUPLICATE_SETTLEMENT")
        expect(page.locator("#casebox")).to_contain_text("pilot-analyst")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert not errors, errors
    browser.close()
    print("Browser, authorization, persistence and mobile width passed")
