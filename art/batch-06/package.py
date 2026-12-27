"""Rebuild this batch through the shared, aspect-preserving exporter."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from package import package

if __name__ == "__main__":
    package(int(here.name.split("-")[-1]))
