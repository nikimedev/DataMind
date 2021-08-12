"""Core CLI for SoloCatalyst."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Iterable, Mapping

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "seed_areas.json"


def load_seed_data(path: Path = DATA_FILE) -> Mapping[str, Iterable[str]]:
    """Load the curated pools for project generation."""
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def choose_one(options: Iterable[str]) -> str:
    """Pick a single option from the provided iterable."""
    return random.choice(list(options))


def generate_seed(data: Mapping[str, Iterable[str]], tone: str | None = None) -> dict:
    """Assemble a fresh project idea from the data pools."""
    return {
        "domain": choose_one(data.get("domains", [])),
        "medium": choose_one(data.get("mediums", [])),
        "mechanic": choose_one(data.get("mechanics", [])),
        "constraint": choose_one(data.get("constraints", [])),
        "tone": tone or choose_one(data.get("tone", [])),
    }


def format_seed(seed: Mapping[str, str], index: int = 1) -> str:
    """Render the generated seed into a human-friendly string."""
    parts = [f"Idea {index}: {seed['tone'].capitalize()} {seed['domain']}"]
    parts.append(f"Deliverable: a {seed['medium']} with {seed['mechanic']}")
    parts.append(f"Notes: {seed['constraint']}")
    return "\n".join(parts)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate bite-sized personal projects.")
    parser.add_argument("-n", "--count", type=int, default=3, help="how many seeds to emit")
    parser.add_argument("-t", "--tone", choices=["playful", "calm", "curious", "reflective"], help="force a tone for all seeds")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data = load_seed_data()

    for idx in range(1, args.count + 1):
        seed = generate_seed(data, tone=args.tone)
        print(format_seed(seed, idx))
        if idx < args.count:
            print("\n---\n")


if __name__ == "__main__":
    main()
