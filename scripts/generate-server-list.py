#!/usr/bin/env python3
"""Generate the public server directory for the NetBlood Pages launcher."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import json
import os
from pathlib import Path


GAME_SECRETS = {
    "blood": ("NBLOOD_GAMENAME", "NBLOOD_CIPHER"),
    "duke": ("REDNUKEM_GAMENAME", "REDNUKEM_CIPHER"),
}


def load_registrations():
    missing = [name for pair in GAME_SECRETS.values() for name in pair if not os.environ.get(name)]
    if missing:
        raise ValueError(f"Set the GameSpy secrets: {', '.join(missing)}")
    return {
        game: {"name": os.environ[name], "cipher": os.environ[cipher]}
        for game, (name, cipher) in GAME_SECRETS.items()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gamespy", type=Path, required=True, help="Path to NetBlood's gamespy.py")
    parser.add_argument("--output", type=Path, required=True, help="Path to write server-list.json")
    args = parser.parse_args()

    spec = importlib.util.spec_from_file_location("gamespy", args.gamespy)
    if not args.gamespy.is_file() or spec is None or spec.loader is None:
        parser.error("--gamespy must point to a Python file from NetBlood")
    gamespy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gamespy)

    try:
        config = gamespy.load_config({"games": load_registrations(), "advertise": False}, {})
    except ValueError as exc:
        parser.error(str(exc))

    discovery = gamespy.Discovery(config)
    servers = []
    with ThreadPoolExecutor(max_workers=len(GAME_SECRETS)) as workers:
        results = workers.map(discovery.entries, GAME_SECRETS)
        for game, entries in zip(GAME_SECRETS, results, strict=True):
            print(f"{game}: {len(entries)} servers")
            for entry in sorted(entries, key=lambda server: (server["address"], server["port"])):
                servers.append({**entry, "game": game, "transport": "direct"})

    args.output.write_text(json.dumps({"servers": servers}, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
