"""Domain logic for the Midmar runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "midmar",
  "title": "Midmar",
  "tagline": "Heritage-sport registry, pedigree, race-performance, and breeding analytics.",
  "description": "Camel racing and Arabian horse registry, pedigree, and analytics platform.",
  "commit": "feat: initialize Midmar heritage sports analytics MVP",
  "ui": "dashboard",
  "banner": "SYNTHETIC ANIMAL RECORDS - NOT VETERINARY OR GENETIC ADVICE",
  "domain": "fictional camel and Arabian horse registry analytics",
  "endpoints": [
    "POST /v1/animals",
    "GET /v1/animals/{id}/pedigree",
    "POST /v1/races",
    "POST /v1/analytics-runs",
    "GET /v1/auctions/index",
    "POST /v1/import/csv",
    "GET /v1/export/csv"
  ],
  "tables": [
    "animals",
    "species",
    "pedigrees",
    "identifiers",
    "genetic_marker_placeholders",
    "races",
    "race_entries",
    "splits",
    "track_conditions",
    "show_events",
    "show_scores",
    "breeding_events",
    "vet_events",
    "training_sessions",
    "auctions",
    "price_indices",
    "analytics_runs"
  ],
  "roadmap": [
    "Reviewed BLUP implementation",
    "RFID adapter",
    "ECAHO scoring rules versioning",
    "farm sync conflict resolution",
    "photo comparison accessibility",
    "animal-welfare records"
  ]
}
''')
SEED = json.loads(r'''
{
  "animals": [
    {
      "id": "camel-1",
      "name": "Layali",
      "species": "camel"
    },
    {
      "id": "camel-2",
      "name": "Barq",
      "species": "camel"
    },
    {
      "id": "horse-1",
      "name": "Naseem",
      "species": "arabian_horse"
    }
  ],
  "pedigrees": [
    {
      "animal_id": "camel-1",
      "parent_id": "camel-2",
      "role": "sire"
    },
    {
      "animal_id": "horse-1",
      "parent_id": "horse-ancestor",
      "role": "dam"
    }
  ],
  "race_entries": [
    {
      "animal_id": "camel-1",
      "distance_m": 4000,
      "time_s": 360,
      "splits_s": [
        92,
        88,
        91,
        89
      ]
    },
    {
      "animal_id": "camel-2",
      "distance_m": 4000,
      "time_s": 390,
      "splits_s": [
        98,
        96,
        97,
        99
      ]
    }
  ]
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


def ancestors(animal_id, pedigrees):
    result = set()
    frontier = [animal_id]
    while frontier:
        current = frontier.pop()
        for link in pedigrees:
            if link["animal_id"] == current and link["parent_id"] not in result:
                result.add(link["parent_id"])
                frontier.append(link["parent_id"])
    return result


def would_create_pedigree_cycle(animal_id, parent_id, pedigrees):
    if animal_id == parent_id:
        return True
    return animal_id in ancestors(parent_id, pedigrees)


def split_speeds(distance_m, splits_s):
    segment = distance_m / len(splits_s)
    return [round(segment / value, 3) for value in splits_s]


def performance_indicator(entries):
    speeds = [entry["distance_m"] / entry["time_s"] for entry in entries]
    return round(sum(speeds) / len(speeds), 3)


def validate_show_score(score):
    if not 0 <= score <= 100:
        raise ValueError("show score must be between 0 and 100")
    return True


def run_demo(payload=None):
    entry = SEED["race_entries"][0]
    return {"cycle_check": would_create_pedigree_cycle("camel-2", "camel-1", SEED["pedigrees"]), "split_speeds": split_speeds(entry["distance_m"], entry["splits_s"]), "indicator": performance_indicator(SEED["race_entries"])}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
