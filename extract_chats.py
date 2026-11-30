"""
usage 
    uv run python extract_chats.py ex1_bernard_v3
"""

import json
import argparse
from pathlib import Path


def extract_unique_chats(movement_dir):
    movement_dir = Path(movement_dir)

    if not movement_dir.exists():
        print(f"Error: Directory not found: {movement_dir}")
        return

    files = sorted(
        movement_dir.glob("*.json"),
        key=lambda p: int(p.stem)
    )

    seen = set()

    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        time = data["meta"]["curr_time"]

        for name, persona in data["persona"].items():
            chat = persona.get("chat")

            if not chat:
                continue

            # Collect unique messages in this chat
            unique_messages = []

            for speaker, utterance in chat:
                key = (speaker, utterance)

                if key in seen:
                    continue

                seen.add(key)
                unique_messages.append((speaker, utterance))

            # Print timestamp and filename once per group
            if unique_messages:
                print(f"[{time}] [{f.name}]")

                for speaker, utterance in unique_messages:
                    print(f"> **{speaker}**: {utterance} <br>")

                print()  # Blank line between groups


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Extract unique chats from movement JSON files."
    )

    parser.add_argument(
        "experiment",
        help="Experiment folder name, e.g. ex1_bernard_v2"
    )

    args = parser.parse_args()

    movement_dir = Path(args.experiment) / "_state/movement"
    extract_unique_chats(movement_dir)
