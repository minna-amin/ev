"""Fetch Ontario EV charging stations from the NREL API and save them as JSON.

The front end never calls the API directly. This script runs on your machine
(and later in a GitHub Action), so the API key never ends up in public code.

Output: public/data/stations.json  (Vite serves everything in public/ as-is)

Run it from the project root, with the virtual environment active:
    python scripts/fetch_stations.py
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# load_dotenv() reads key=value lines from .env into environment variables.
load_dotenv()

API_KEY = os.getenv("NREL_API_KEY")
OUTPUT = Path(__file__).resolve().parent.parent / "public" / "data" / "stations.json"


def main():
    if not API_KEY:
        raise SystemExit("NREL_API_KEY is missing. Copy .env.example to .env and add your key.")

    # TODO (your turn): call the API, keep the fields the app needs, write OUTPUT.
    print("API key loaded. Ready to write the fetch step.")


if __name__ == "__main__":
    main()
