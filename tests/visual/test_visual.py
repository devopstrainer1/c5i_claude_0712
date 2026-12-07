"""Visual regression gate. APP_URL=http://localhost:8599 pytest tests/visual
Never overwrites baselines. First run saves candidates and FAILS by design."""
import os
from pathlib import Path
import pytest
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

URL = os.environ.get("APP_URL", "http://localhost:8599")
HERE = Path(__file__).parent
WIDTHS = [1440, 1024, 390]
THRESHOLD = 0.005  # 0.5 percent of pixels


def _shot(width, path):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": width, "height": 900})
        pg.goto(URL)
        pg.wait_for_load_state("networkidle")
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(path), full_page=True)
        b.close()


@pytest.mark.parametrize("width", WIDTHS)
def test_visual(width):
    cur = HERE / "current"; cur.mkdir(exist_ok=True)
    base = HERE / "baseline" / f"{width}.png"
    cur_img = cur / f"{width}.png"
    _shot(width, cur_img)
    if not base.exists():
        cand = HERE / "candidate"; cand.mkdir(exist_ok=True)
        (cand / f"{width}.png").write_bytes(cur_img.read_bytes())
        pytest.fail(f"No baseline for {width}px. Review tests/visual/candidate/{width}.png then move it to baseline/.")
    a, b = Image.open(base).convert("RGB"), Image.open(cur_img).convert("RGB")
    if a.size != b.size:
        pytest.fail(f"Size differs at {width}px: {a.size} vs {b.size}")
    diff = ImageChops.difference(a, b).convert("L")
    changed = sum(1 for px in diff.getdata() if px > 16) / (a.size[0] * a.size[1])
    assert changed <= THRESHOLD, f"{changed:.2%} pixels differ at {width}px (limit {THRESHOLD:.1%})"
