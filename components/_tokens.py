import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "design-system" / "tokens.json"
TOKENS = json.loads(_PATH.read_text())
