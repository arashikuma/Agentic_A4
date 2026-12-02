import json
import pandas as pd

BASELINE_LOG = r"logs\ex4_baseline\2026-12-01_14-07-08_1a530fe3\run.jsonl"
IMPROVED_LOG = r"logs\ex4_improved\2026-12-01_14-53-58_99fa9130\run.jsonl"
CUTOFF_TIME = "2023-02-13T08:53:30Z"  # Align end time for fair comparison


def analyze_run(filepath, label):
    events = []
    activities = []
    thoughts = []

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            data = json.loads(line)
            sim_time = data.get("sim_time", "")
            if sim_time > CUTOFF_TIME:
                continue

            msg = data.get("msg")
            persona = data.get("persona")

            if msg == "add_thought":
                thoughts.append({
                    "persona": persona, "sim_time": sim_time,
                    "text": data.get("embedding_key"), "valence": data.get("valence")
                })
            elif msg == "set_activity":
                activities.append({
                    "persona": persona, "sim_time": sim_time,
                    "address": data.get("address"), "duration": data.get("duration")
                })
            elif msg == "add_event":
                events.append({
                    "persona": persona, "sim_time": sim_time,
                    "text": data.get("embedding_key"), "valence": data.get("valence")
                })

    df_ev = pd.DataFrame(events)
    df_act = pd.DataFrame(activities)

    # Filter out object status events
    agent_ev = df_ev[~df_ev["text"].str.contains(
        "is occupied|is idle|is empty|is off|is unused|is vacant|is full", na=False
    )].copy()

    # 1. Print morning plans
    print("\nInitial Daily Plans")
    for t in thoughts[:3]:
        print(f"- {t['persona']}: {t['text']}")

    # 2. Sample actions from 07:45 - 08:53
    print("\n Morning Shift Actions (07:45 - 08:53)")
    for p in ["Bernard Lowe", "Dolores Abernathy", "Maeve Millay"]:
        sub = agent_ev[(agent_ev["persona"] == p) & (
            agent_ev["sim_time"] >= "2023-02-13T07:45:00Z")]
        print(f"\n* {p}:")
        for _, row in sub.iterrows():
            print(f"  {row['sim_time'][11:19]} | {row['text']}")

    # 4.3 Rule effectiveness metrics
    print(f"\nPlan Quality Metrics {label}]")
    repeated_count = 0
    for p in ["Bernard Lowe", "Dolores Abernathy", "Maeve Millay"]:
        p_ev = agent_ev[agent_ev["persona"] == p]
        # Count specfic action descriptions (7)
        rep = (p_ev["text"] == p_ev["text"].shift(1)).sum()
        repeated_count += rep
        # First time arriving at Hobbs Cafe (10)
        cafe_act = df_act[(df_act["persona"] == p) & (
            df_act["address"].str.contains("Hobbs Cafe", na=False))]
        arrive_time = cafe_act["sim_time"].iloc[0][11:19] if len(
            cafe_act) > 0 else "Not arrived"
        print(
            f"{p}: Unique actions={p_ev['text'].nunique()}, Repeated steps={rep}, Cafe arrival={arrive_time}")

    break_ev = agent_ev[agent_ev["text"].str.contains(
        "break|rest|water|drink|eat|breakfast|snack", case=False, na=False)]
    print(f"Break/meal action(8): {len(break_ev)}")
    print(
        f"Total activity: {len(df_act)} (Mean duration: {df_act['duration'].mean():.1f} min)")
    print(
        f"Unique locations(10): {df_act['address'].nunique()}")

    # 4.4 Downstream effects
    chat_ev = agent_ev[agent_ev["text"].str.contains(
        "chat|convers|talk|greet|say|ask|tell", case=False, na=False)]
    print(f"\n4.4 Downstream Effects{label}]")
    print(f"interaction: {len(chat_ev)}")
    for p in ["Bernard Lowe", "Dolores Abernathy", "Maeve Millay"]:
        p_val = df_ev[df_ev["persona"] == p]["valence"].mean()
        print(f"- Mean event valence ({p}): {p_val:.3f}")
    print("\n")


analyze_run(BASELINE_LOG, "BEFORE (Baseline)")
analyze_run(IMPROVED_LOG, "AFTER (Improved)")
