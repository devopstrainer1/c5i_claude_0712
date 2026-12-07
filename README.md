# Day 9 Lab Kit
Advanced AI Capability Program - production UI security.
Everything here is FAKE/test data. Never paste a real key, name or account number.

Streamlit repository :
  .streamlit/  design-system/  components/  prototype/  tests/  planted/  data/  sample_app/  .env.example


Setup:
  pip install streamlit playwright pytest pillow axe-playwright-python
  playwright install chromium

lab1: prototype/legacy_screen.py is the deliberately bad prototype.
  Gates: tests/visual/test_visual.py and tests/a11y/test_a11y.py
  Run the app first:  streamlit run pages/<screen>.py --server.port 8599
  Then: APP_URL=http://localhost:8599 pytest tests/visual tests/a11y
  First visual run fails by design (no baseline): review tests/visual/candidate/, then move the approved images into tests/visual/baseline/.

lab2: sample_app/ holds planted vulnerabilities and a test-only .env.
  planted/ holds the leaked-key and injection files used in the demo lab. Keep this kit PRIVATE; do not publish planted/.
