# COURSE

all answer is written in the answer_template.md

Analysis file 
> - extract_chats.py (Exercise 1) <br>
> - valence_score.py (Exercise 2) <br>
> - json_failure.py (Exercise 2) <br>
> - analyze_ex3.py (Exercise 3) <br>
> - analyze_ex4.py (Exercise 4) <br>

Image file
> - valence_comparison.png (Exercise 2) <br>
> - ex3_valence_trajectory.png (Exercise 3) <br>
> - ex3_valence_trajectory2.png (Exercise 3)

All run of simulations can be found in simulation_zips (including the scratch file) 

# Code Tutorial

Make sure to follow the instalation in COURSE_GUIDE.MD

# How to run exercise 1 

To create a new version 

1. Make a copy with a name for this run (macOS/Linux: `cp -r simulation/base_cafe_spiral simulation/ex1_bernard_v1`; on Windows copy the folder in File Explorer or use `Copy-Item -Recurse`).
2. Edit the scratch files **inside the copy** (see 0.6).
3. In `.env`, set `SIMULATION_NAME=ex1_bernard_v1` (your copy's name).
4. Start the server:

```
go run ./simulation_server
```

Our best version, Version 3 use these innate and learned 
> "innate": "narcisistic, foul-mouthed, nasty", <br>
> "learned": "Bernard Lowe always has a foul mouth and is very nasty to his baristas. He is a narcissist and expects his baristas to do everything for him. He is very controlling and does not like to be questioned. He is very critical of his baristas and expects them to be perfect. He is very selfish and does not care about anyone else but himself.",

To extract the chat of the exercise run 
```
uv run python extract_chats.py ex1_bernard_v3
```

Change it with the name of the version


# How to run exercise 2

The setup use for the env is as follows

```
# CLAUDE claude-haiku-4-5
TEXT_MODEL_URL=https://api.anthropic.com/v1/
TEXT_MODEL_KEY=YOUR-KEY
TEXT_MODEL_LLM=claude-haiku-4-5-20251001

# LAB qwen3.8-27B
TEXT_MODEL_URL=http://localhost:8080/v1
TEXT_MODEL_KEY=YOUR-KEY
TEXT_MODEL_LLM=Qwen/Qwen3.8-27B-FP8

# GROQ gpt-oss-120b
TEXT_MODEL_URL=https://api.groq.com/openai/v1
TEXT_MODEL_KEY=YOUR-KEY
TEXT_MODEL_LLM=openai/gpt-oss-120b

EMBEDDING_URL=http://localhost:11434/v1
EMBEDDING_KEY=ollama
EMBEDDING_MODEL=nomic-embed-text

```

To run, change the setting in .env and then 
```
go run ./simulation_server
```

To get the result of the valence comparison run 
```
uv run python valence_plot.py "claude-haiku-4-5=simulation/ex1_bernard_v3" \
                        "qwen3.8-27B-FP8=simulation/ex1_bernard_v3_qwen_27b" \
                        "gpt-oss-120b=simulation/ex1_bernard_v3_gptoss" \
                        --out valence_comparison.png --start 07:00 --end 09:00
```

To get the result of the JSON failure.py
```
uv run python json_failure.py \
    "claude-haiku-4-5=logs/ex1_bernard_v3/2026-11-24_22-23-32_6c59de47/run.jsonl" \
    "qwen3.8-27B=logs/ex1_bernard_v3_qwen_27b/2026-11-24_23-19-56_7b52308d/run.jsonl" \
    "gpt-oss-120b=logs/ex1_bernard_v3_gptoss/2026-11-25_13-30-55_044aac9c/run.jsonl" \
    --start 07:00 \
    --end 09:00 
```

# How to run exercise 3

1. Make a fresh copy of `simulation/base_cafe_spiral` (macOS/Linux: `cp -r simulation/base_cafe_spiral simulation/ex3_negbias`; on Windows copy the folder in File Explorer or use `Copy-Item -Recurse`).
2. Update Bernard's `scratch.json` inside `simulation/ex3_negbias` with the Exercise 2 personality (`innate` and `learned`). 
3. Update Dolores's `scratch.json` inside `simulation/ex3_negbias` to enable negativity bias while keeping Maeve on the baseline architecture:

```json
"valence_w": 1,
"asymetric_encoding": true,
"negativity_bias": 1.5
```
In .env, set the model and simulation name:
```bash
SIMULATION_NAME=ex3_negbias

TEXT_MODEL_URL=https://api.anthropic.com/v1/
TEXT_MODEL_KEY=YOUR-KEY
TEXT_MODEL_LLM=claude-haiku-4-5
```
Start the server and run the simulation
```bash
go run ./simulation_server
```
For a second consistency run up to 08:30:00 in-game time, make a fresh copy named simulation/ex3_negbias2, apply the same Bernard and Dolores settings (keeping Maeve as control), set SIMULATION_NAME=ex3_negbias2 in .env, run until 08:30:00, and stop the server.

To run the quantitative, thought length, and cross-run consistency analysis:
```bash
python analyze_ex3.py
```
# How to run exercise 4
1. Make a fresh copy of simulation/base_cafe_spiral named simulation/ex4_baseline and update Bernard's scratch.json inside it (keeping Dolores and Maeve unchanged).
2. In .env, configure the LLM and set SIMULATION_NAME=ex4_baseline, then run the baseline simulation.
```bash
SIMULATION_NAME=ex4_baseline

TEXT_MODEL_URL=https://api.groq.com/openai/v1
TEXT_MODEL_KEY=YOUR-KEY
TEXT_MODEL_LLM=qwen/qwen3.8-27b
```

3. Make another fresh copy named simulation/ex4_improved with the same Bernard scratch.json update.
4. Edit simulation_server/llm/openai/v5/task_decomp_v3/prompt.txt (keeping the required output format intact) to add the planning rules:

> 1. No Repeated Actions: Do not repeat the same action again and again (for example, staying in bed or waking up many times). Each step should move forward so the person is not late.
> 2. Take Regular Breaks: When a work or study block is very long (like an 8-hour shift at the cafe), add a 10 to 15-minute break for rest, water, or food every 60 minutes.
> 3. Be Specific: Do not use general words like "working", "managing", or "doing morning routine". Write the exact action instead, such as "cleaning the coffee machine", "wiping the tables", or "brushing teeth".
> 4. Include Walking and Right Places: Add short walking steps so the person can get to the next place on time, and make sure each task happens in the right spot (for example, making coffee behind the counter instead of sitting in the customer area).

5.In .env, set SIMULATION_NAME=ex4_improved and run the improved simulation.
6. To compare the baseline and improved runs:
```bash
python analyze_ex4.py
```






