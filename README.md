# Day 8-9 Lab Starter Kit
Advanced AI Capability Program - Day 8 (production UI) and Day 9 (security).
Everything here is FAKE/test data. Never paste a real key, name or account number.

Copy these folders into your Day 7 Streamlit repository (branch day8-start):
  .streamlit/  design-system/  components/  prototype/  tests/  planted/  data/  sample_app/  .env.example

Note: .streamlit/ is a hidden folder. If your repo already has .streamlit/config.toml, merge the [theme] block instead of overwriting.

Setup:
  pip install streamlit playwright pytest pillow axe-playwright-python
  playwright install chromium

Day 8 lab: prototype/legacy_screen.py is the deliberately bad prototype.
  Gates: tests/visual/test_visual.py and tests/a11y/test_a11y.py
  Run the app first:  streamlit run pages/<screen>.py --server.port 8599
  Then: APP_URL=http://localhost:8599 pytest tests/visual tests/a11y
  First visual run fails by design (no baseline): review tests/visual/candidate/, then move the approved images into tests/visual/baseline/.

Day 9 lab: sample_app/ holds planted vulnerabilities and a test-only .env.
  planted/ holds the leaked-key and injection files used in the demo lab. Keep this kit PRIVATE; do not publish planted/.
