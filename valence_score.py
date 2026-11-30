"""Plot valence trajectories for one or more simulation runs (Exercise 2.3 / 3.4).

Usage (from the repository root):
  python valence_plot.py "claude-haiku-4-5=simulation/ex1_bernard_v3" \
                         "qwen3.8-27B-FP8=simulation/ex1_bernard_v3_qwen_27b" \
                          "gpt-oss-120b=simulation/ex1_bernard_v3_gptoss" \
                         --out valence_comparison.png

  ...or point at simulation folders (reads each agent's nodes.json):
  python valence_plot.py "Gemini=simulation/ex1_bernard_v3" "Qwen=simulation/base_cafe_spiral_qwen"

Time window (default --start 06:00, no end):
  --start 08:30 --end 14:00                          time of day, applied to every day
  --start "2023-02-13 08:30" --end "2023-02-13 14:00"  exact date-times

Each run gets its own panel: dots are individual memories (events, thoughts,
chats), lines are a rolling mean per agent. Also prints mean / SD / min / max per model and agent.
"""
import argparse
import json
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

AGENT_COLORS = {"Dolores Abernathy": "#2a78d6", "Maeve Millay": "#c1452b", "Bernard Lowe": "#3c8f4a"}


def load_nodes(folder):
    """Read valence from simulation/<run>/personas/*/bootstrap_memory/associative_memory/nodes.json."""
    rows = []
    for nodes_file in sorted(Path(folder).glob("personas/*/bootstrap_memory/associative_memory/nodes.json")):
        agent = nodes_file.parts[-4]
        for node in json.loads(nodes_file.read_text(encoding="utf-8")).values():
            if node.get("valence") is None or not node.get("created"):
                continue
            rows.append({"time": pd.to_datetime(node["created"]), "agent": agent,
                         "valence": float(node["valence"]), "kind": node.get("type")})
    return rows


def parse_bound(value):
    """'HH:MM' -> datetime.time (time of day); anything with a date -> pd.Timestamp."""
    if value is None:
        return None
    if "-" in value or "/" in value:
        return pd.Timestamp(value)
    return pd.to_datetime(value, format="%H:%M").time()


def in_window(times, start, end):
    mask = pd.Series(True, index=times.index)
    for bound, keep in ((start, lambda t, b: t >= b), (end, lambda t, b: t <= b)):
        if bound is None:
            continue
        mask &= keep(times if isinstance(bound, pd.Timestamp) else times.dt.time, bound)
    return mask


def load(path, start, end):
    if Path(path).is_dir():
        df = pd.DataFrame(load_nodes(path)).sort_values("time")
        return df[in_window(df["time"], start, end)]
    rows = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            try:
                d = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if d.get("valence") is None or not d.get("persona"):
                continue
            rows.append({"time": pd.to_datetime(d["sim_time"]), "agent": d["persona"],
                         "valence": float(d["valence"]), "kind": d.get("node_type", d.get("msg"))})
    df = pd.DataFrame(rows).sort_values("time")
    return df[in_window(df["time"], start, end)]


def stats_row(label, agent, v):
    return (f"{label:<14}{agent:<20}{len(v):>5}{v.mean():>8.2f}{v.std():>7.2f}"
            f"{v.min():>7.2f}{v.max():>7.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+", help='"Label=path/to/run.jsonl"')
    ap.add_argument("--out", default="valence_comparison.png")
    ap.add_argument("--window", type=int, default=8, help="rolling-mean window (memories)")
    ap.add_argument("--start", default="06:00",
                    help='keep memories from this time: "HH:MM" or "YYYY-MM-DD HH:MM" (default 06:00, drops overnight plans)')
    ap.add_argument("--end", default=None,
                    help='keep memories up to this time: "HH:MM" or "YYYY-MM-DD HH:MM" (default: no end)')
    args = ap.parse_args()
    start, end = parse_bound(args.start), parse_bound(args.end)

    fig, axes = plt.subplots(len(args.runs), 1, figsize=(10, 3.4 * len(args.runs)), sharey=True, squeeze=False)
    print(f"{'model':<14}{'agent':<20}{'n':>5}{'mean':>8}{'sd':>7}{'min':>7}{'max':>7}")
    for ax, spec in zip(axes[:, 0], args.runs):
        label, path = spec.split("=", 1)
        df = load(path, start, end)
        for agent, g in df.groupby("agent"):
            c = AGENT_COLORS.get(agent, None)
            ax.scatter(g["time"], g["valence"], s=12, alpha=0.3, color=c)
            ax.plot(g["time"], g["valence"].rolling(args.window, min_periods=1).mean(),
                    lw=2, color=c, label=agent)
            print(stats_row(label, agent, g["valence"]))
        print(stats_row(label, "ALL", df["valence"]))
        ax.axhline(0, color="grey", lw=0.8, ls="--")
        ax.set_title(f"{label}  (overall SD = {df['valence'].std():.2f})", loc="left")
        ax.set_ylabel("valence")
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
        ax.grid(alpha=0.25)
        ax.legend(loc="lower left", fontsize=8, frameon=False)
    axes[-1, 0].set_xlabel("in-game time")
    window = f"{args.start} – {args.end or 'end'}"
    fig.suptitle(f"Valence trajectories per model, {window} (dots = memories, lines = rolling mean)")
    fig.tight_layout()
    fig.savefig(args.out, dpi=150)
    print("saved", args.out)


if __name__ == "__main__":
    main()