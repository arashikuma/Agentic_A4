import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

LOG_PATH = r"logs\ex3_negbias\2026-11-30_22-09-26_8c97f6f7\run.jsonl"
# LOG_PATH = r"logs\ex3_negbias\2026-12-02_14-13-29_9c7cd70d\run.jsonl"

#  Load data from run.jsonl
records = []
with open(LOG_PATH, "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)
        msg = data.get("msg")
        if msg in ["add_event", "add_thought", "add_reflection"]:
            text = data.get("embedding_key", "")
            # Filter out background object status logs
            if any(k in text for k in ["is occupied", "is idle", "is empty", "is off", "is unused", "is vacant", "is full"]):
                continue
            records.append({
                "time": pd.to_datetime(data.get("sim_time")),
                "type": msg,
                "persona": data.get("persona"),
                "text": text,
                "valence": data.get("valence")
            })

df = pd.DataFrame(records).dropna(subset=["valence"])
df = df[df["persona"].isin(["Dolores Abernathy", "Maeve Millay"])]


def cohens_d(x, y):
    """Function to compute Cohen's d"""
    nx, ny = len(x), len(y)
    if nx < 2 or ny < 2:
        return np.nan
    pooled_std = np.sqrt(((nx - 1) * np.var(x, ddof=1) +
                         (ny - 1) * np.var(y, ddof=1)) / (nx + ny - 2))
    return (np.mean(x) - np.mean(y)) / pooled_std if pooled_std > 0 else 0.0


def interpret_d(d):
    ad = abs(d)
    if ad < 0.2:
        return "negligible"
    elif ad < 0.5:
        return "small"
    elif ad < 0.8:
        return "medium"
    else:
        return "large"


# Compute stats separately for Events and Thoughts
print("VALENCE STATS & COHEN'S D")
for item_type in ["add_event", "add_thought"]:
    sub = df[df["type"] == item_type]
    d_val = sub[sub["persona"] == "Dolores Abernathy"]["valence"]
    m_val = sub[sub["persona"] == "Maeve Millay"]["valence"]
    d = cohens_d(d_val, m_val)
    print(f"\n[{item_type}]")
    print(
        f"Dolores (n={len(d_val)}): Mean = {d_val.mean():.3f}, SD = {d_val.std():.3f}")
    print(
        f"Maeve   (n={len(m_val)}): Mean = {m_val.mean():.3f}, SD = {m_val.std():.3f}")
    print(f"Cohen's d = {d:.3f} ({interpret_d(d)} effect)")


d_all = df[df["persona"] == "Dolores Abernathy"]["valence"]
m_all = df[df["persona"] == "Maeve Millay"]["valence"]
print(f"Overall Dolores: Mean={d_all.mean():.3f}, SD={d_all.std():.3f}")
print(f"Overall Maeve:   Mean={m_all.mean():.3f}, SD={m_all.std():.3f}")
print(
    f"Overall Cohen's d: {cohens_d(d_all, m_all):.3f} ({interpret_d(cohens_d(d_all, m_all))})")

# 3.3 Thought description comparison
print("\nTHOUGHT DESCRIPTION LENGTH COMPARISON")
thoughts = df[df["type"] == "add_thought"].copy()
thoughts["char_len"] = thoughts["text"].str.len()
thoughts["word_len"] = thoughts["text"].str.split().str.len()

for p in ["Dolores Abernathy", "Maeve Millay"]:
    p_th = thoughts[thoughts["persona"] == p]
    print(
        f"{p}: Avg chars = {p_th['char_len'].mean():.1f}, Avg words = {p_th['word_len'].mean():.1f}")

print("\n Negative Thought Examples (Valence <= -2)")
neg_th = thoughts[thoughts["valence"] <= -2].sort_values("time")
for _, row in neg_th.iterrows():
    print(f"[{row['time'].strftime('%H:%M:%S')}] {row['persona']} (val={row['valence']}, chars={row['char_len']}): {row['text']}")

# Check Reflections / Memory Intrusion
print("\nREFLECTION / MEMORY INTRUSION CHECK")
refs = df[df["type"] == "add_reflection"]
print(f"Total reflections found: {len(refs)}")
for _, row in refs.iterrows():
    print(f"[{row['time'].strftime('%H:%M:%S')}] {row['persona']} (val={row['valence']}): {row['text']}")

# Plot Dolores's and Maeve's valence trajectories on the same chart.
plt.figure(figsize=(10, 5))
colors = {"Dolores Abernathy": "#d62728", "Maeve Millay": "#1f77b4"}
labels = {
    "Dolores Abernathy": "Dolores", "Maeve Millay": "Maeve"}

for p in ["Dolores Abernathy", "Maeve Millay"]:
    p_df = df[df["persona"] == p].sort_values("time")
    # Plot raw points and rolling mean trendline
    plt.scatter(p_df["time"], p_df["valence"],
                color=colors[p], alpha=0.35, s=20)
    rolling = p_df.set_index("time")["valence"].rolling("15min").mean()
    plt.plot(rolling.index, rolling.values,
             color=colors[p], linewidth=2.2, label=labels[p])

plt.axhline(0, color="gray", linestyle="--", linewidth=1)
plt.title("Valence Trajectory Over Time: Dolores vs. Maeve", fontsize=13)
plt.xlabel("Simulation Time", fontsize=11)
plt.ylabel("Emotional Valence", fontsize=11)
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("ex3_valence_trajectory.png", dpi=300)
print("\nSaved plot to ex3_valence_trajectory.png")


# 3.5 Consistency across runs (aligned at 08:30:00 for fair comparison)
print("\nCONSISTENCY ACROSS RUNS")
RUN2_PATH = r"logs\ex3_negbias2\2026-12-02_15-00-23_570d22c1\run.jsonl"


def get_run_stats(path, cutoff="2023-02-13T08:30:00Z"):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            if d.get("sim_time", "") > cutoff:
                continue
            if d.get("msg") in ["add_event", "add_thought", "add_reflection"]:
                txt = d.get("embedding_key", "")
                if any(k in txt for k in ["is occupied", "is idle", "is empty", "is off", "is unused", "is vacant", "is full"]):
                    continue
                rows.append({"persona": d.get("persona"),
                            "valence": d.get("valence")})
    sub_df = pd.DataFrame(rows).dropna(subset=["valence"])
    dol = sub_df[sub_df["persona"] == "Dolores Abernathy"]["valence"]
    mae = sub_df[sub_df["persona"] == "Maeve Millay"]["valence"]
    d_val = cohens_d(dol, mae)
    return dol.mean(), dol.std(), mae.mean(), mae.std(), d_val


for idx, p in enumerate([LOG_PATH, RUN2_PATH], 1):
    dm, dsd, mm, msd, cd = get_run_stats(p)
    print(f"Run {idx} (up to 08:30): Dolores={dm:.3f} (SD={dsd:.3f}) | Maeve={mm:.3f} (SD={msd:.3f}) | Cohen's d={cd:.3f} ({interpret_d(cd)})")
