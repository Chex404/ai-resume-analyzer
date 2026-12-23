import sys
from pathlib import Path

# The backend imports its own modules as "app.…", so put backend/ on the path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
