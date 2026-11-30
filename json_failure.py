
"""Count LLM calls and JSON validation failures within a simulation time range.

Usage:
  uv run python json_failure.py \
    --start 07:00 \
    --end 09:00 \
    "claude-haiku-4-5=logs/ex1_bernard_v3/2026-11-24_22-23-32_6c59de47/run.jsonl" \
    "qwen3.8-27B=logs/ex1_bernard_v3_qwen_27b/2026-11-24_23-19-56_7b52308d/run.jsonl" \
    "gpt-oss-120b=logs/ex1_bernard_v3_gptoss/2026-11-25_13-30-55_044aac9c/run.jsonl"

Events without sim_time are included once the start boundary
has been reached. Reading stops when sim_time reaches the end.
"""

import json
import argparse
from collections import Counter
from datetime import datetime

FORMAT_RETRY_REASONS = {
    "json_unmarshal",
    "json_validation",
    "validation"
}


def parse_time(value):
    """Parse HH:MM into a datetime.time object."""
    if not value:
        return None

    try:
        return datetime.strptime(value, "%H:%M").time()
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid time '{value}'. Expected HH:MM, e.g. 07:00."
        )


def parse_sim_time(value):
    """Extract time from the simulation timestamp."""
    if not value:
        return None

    try:
        return datetime.fromisoformat(
            value.replace("Z", "+00:00")
        ).time()
    except ValueError:
        return None


def count(path, start_time=None, end_time=None):
    c = Counter()
    started = start_time is None

    with open(path, encoding="utf-8") as f:
        for raw in f:
            try:
                d = json.loads(raw)
            except json.JSONDecodeError:
                continue

            # Use sim_time to determine simulation boundaries.
            sim_time = parse_sim_time(d.get("sim_time"))

            # Stop once the simulation reaches the end time.
            if end_time and sim_time and sim_time >= end_time:
                break

            # Wait until the simulation reaches the start time.
            if not started:
                if sim_time is None or sim_time < start_time:
                    continue

                started = True

            # Count all relevant events, including those without sim_time.
            msg = d.get("msg")

            if msg == "llm_call_start":
                c["calls"] += 1

            elif msg == "llm_call_ok":
                c["ok"] += 1

            elif msg == "llm_retry":
                reason = d.get("reason") or "other"
                err = str(d.get("err", "")).lower()

                if (
                    reason in FORMAT_RETRY_REASONS
                    or "validat" in err
                ):
                    c["failed"] += 1
                else:
                    c["other_retry"] += 1

                c[f"retry:{reason}"] += 1

            elif msg == "llm_json_validation_error":
                c["failed"] += 1

            elif msg == "llm_call_fail":
                err = str(d.get("err", "")).lower()

                if "json" in err and "validat" in err:
                    c["failed"] += 1
                else:
                    c["other_errors"] += 1

    return c


def main():
    parser = argparse.ArgumentParser(
        description="Count LLM calls and JSON validation failures."
    )

    parser.add_argument(
        "--start",
        type=parse_time,
        help="Start simulation time (HH:MM)"
    )

    parser.add_argument(
        "--end",
        type=parse_time,
        help="End simulation time (HH:MM)"
    )

    parser.add_argument(
        "runs",
        nargs="+",
        help="Run specifications in LABEL=PATH format"
    )

    args = parser.parse_args()

    if args.start and args.end and args.start >= args.end:
        parser.error("--start must be earlier than --end")

    rows = []

    for spec in args.runs:
        if "=" not in spec:
            parser.error(f"Invalid run specification: {spec}")

        label, path = spec.split("=", 1)

        try:
            result = count(path, args.start, args.end)
        except FileNotFoundError:
            parser.error(f"File not found: {path}")

        rows.append((label, result))

    print("\nSimulation time range:")
    print(f"Start: {args.start or 'Beginning'}")
    print(f"End:   {args.end or 'Until end'}\n")

    print("| | " + " | ".join(l for l, _ in rows) + " |")
    print("|---|" + "---|" * len(rows))

    print(
        "| Total LLM calls | "
        + " | ".join(str(c["calls"]) for _, c in rows)
        + " |"
    )

    print(
        "| Failed validations | "
        + " | ".join(str(c["failed"]) for _, c in rows)
        + " |"
    )

    print(
        "| Failure rate | "
        + " | ".join(
            f"{100 * c['failed'] / c['calls']:.2f}%"
            if c["calls"] else "-"
            for _, c in rows
        )
        + " |"
    )

    print()

    for label, c in rows:
        extra = {
            k: v for k, v in c.items()
            if k not in ("calls", "failed")
        }
        print(f"{label}: {extra}")


if __name__ == "__main__":
    main()
