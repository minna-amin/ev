"""Fetch Ontario EV charging stations from the NLR (formerly NREL) API.

Writes public/data/stations.json. Run from the project root with .venv active:
    python scripts/fetch_stations.py
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import truststore

# Use the Windows certificate store (needed behind ESET SSL filtering).
# Must run before importing requests.
truststore.inject_into_ssl()

import requests  # noqa: E402
from dotenv import load_dotenv  # noqa: E402

load_dotenv()  # reads .env into environment variables

API_KEY = os.getenv("NREL_API_KEY")
OUTPUT = Path(__file__).resolve().parent.parent / "public" / "data" / "stations.json"


def slim(station):
    """Keep only the fields the app uses, with short names."""
    return {
        "id": station["id"],
        "name": station["station_name"],
        "address": station["street_address"],
        "city": station["city"],
        "postal": station["zip"],
        "lat": station["latitude"],
        "lng": station["longitude"],
        "l2": station["ev_level2_evse_num"] or 0,  # API uses null for none
        "dc": station["ev_dc_fast_num"] or 0,
        "connectors": station["ev_connector_types"] or [],
        "network": station["ev_network"],
        "pricing": station["ev_pricing"],
        "hours": station["access_days_time"],
        "restricted": bool(station["restricted_access"]),  # null -> False
    }


def main():
    if not API_KEY:
        raise SystemExit("NREL_API_KEY is missing. Copy .env.example to .env and add your key.")

    url = "https://developer.nlr.gov/api/alt-fuel-stations/v1.json"
    headers = {"X-Api-Key": API_KEY}  # header, not URL, keeps the key out of logs
    params = {
        "fuel_type": "ELEC",
        "country": "CA",
        "state": "ON",
        "status": "E",  # open stations only (skip planned/temporarily closed)
        "limit": "all",
    }

    response = requests.get(url, params=params, headers=headers, timeout=60)
    response.raise_for_status()
    data = response.json()

    stations = [slim(s) for s in data["fuel_stations"]]

    output = {
        "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "count": len(stations),
        "stations": stations,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, separators=(",", ":"))  # compact

    size_kb = OUTPUT.stat().st_size / 1024
    print(f"Saved {len(stations)} stations to {OUTPUT.name} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
