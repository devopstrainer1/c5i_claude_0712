# Contains PLANTED vulnerability: path traversal (Lab 9 Task 1)
import os
DOCS_DIR = os.path.join(os.path.dirname(__file__), "docs")

def load_document(filename: str) -> str:
    path = os.path.join(DOCS_DIR, filename)   # user input joined unchecked
    with open(path) as f:
        return f.read()
