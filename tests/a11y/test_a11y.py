"""Accessibility gate (axe-core). APP_URL=http://localhost:8599 pytest tests/a11y
Fails on serious or critical violations."""
import os
from playwright.sync_api import sync_playwright
from axe_playwright_python.sync_playwright import Axe

URL = os.environ.get("APP_URL", "http://localhost:8599")


def test_no_serious_or_critical_violations():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(URL); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(1500)
        results = Axe().run(pg)
        b.close()
    bad = [v for v in results.response["violations"] if v["impact"] in ("serious", "critical")]
    msg = "\n".join(f'{v["id"]} ({v["impact"]}): {v["help"]} -> {[n["target"] for n in v["nodes"]][:3]}' for v in bad)
    assert not bad, "Accessibility violations:\n" + msg
