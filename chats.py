"""Print the conversations from a simulation run.

Usage (from the repository root):

  python analysis/chats.py logs/<run_name>/<timestamp>_<id>/run.jsonl
      One line per chat memory from the log: sim time, agent, valence, summary.
      (The log only holds a one-sentence summary of each chat, not the lines spoken.)

  python analysis/chats.py simulation/<run_name>
      Full transcripts, read from the agents' nodes.json files, deduplicated
      (both participants store the same chat) and sorted by time.

Options:
  --persona "Bernard Lowe"   only chats involving this agent
  --out chats.md             also write the output to a file
"""
import argparse
import json
from pathlib import Path


def from_log(path, persona):
    lines = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            try:
                d = json.loads(raw)
            except json.JSONDecodeError:
                continue
            if d.get("msg") != "add_chat":
                continue
            who = d.get("persona", "?")
            summary = d.get("embedding_key", "")
            if persona and persona != who and persona not in summary:
                continue
            t = str(d.get("sim_time", ""))[:19].replace("T", " ")
            lines.append(f"{t} | {who} | valence {d.get('valence')} | {summary}")
    return [f"# Chat memories in {path} ({len(lines)})", ""] + lines


def from_sim(folder, persona):
    convos = {}
    for nodes_file in sorted(Path(folder).glob("personas/*/bootstrap_memory/associative_memory/nodes.json")):
        agent = nodes_file.parts[-4]
        for node in json.loads(nodes_file.read_text(encoding="utf-8")).values():
            if node.get("type") != "chat" or not node.get("filling"):
                continue
            utts = tuple((u[0], u[1]) for u in node["filling"])
            if persona and persona not in {s for s, _ in utts}:
                continue
            c = convos.setdefault(utts, {"created": node["created"], "valence": {}})
            c["created"] = min(c["created"], node["created"])
            c["valence"][agent] = node.get("valence")
            c["nodes"][agent] = node_id

    out = [f"# Conversations in {folder} ({len(convos)})", ""]
    for i, (utts, c) in enumerate(sorted(convos.items(), key=lambda kv: kv[1]["created"]), 1):
        vals = ", ".join(f"{a.split()[0]}={v}" for a, v in c["valence"].items())
        out.append(f"## {i}. {c['created']}  (valence as rated by: {vals})")
        out.append("")
        out += [f"> **{s}:** {t}  " for s, t in utts]
        out.append("")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", help="a run.jsonl log file or a simulation/<run_name> folder")
    ap.add_argument("--persona", help="only chats involving this agent, e.g. 'Bernard Lowe'")
    ap.add_argument("--out", help="also write the result to this file")
    args = ap.parse_args()

    src = Path(args.source)
    if src.is_dir():
        lines = from_sim(src, args.persona)
    elif src.is_file():
        lines = from_log(src, args.persona)
    else:
        ap.error(f"{src} does not exist")

    text = "\n".join(lines)
    print(text)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"\nwritten to {args.out}")


if __name__ == "__main__":
    main()