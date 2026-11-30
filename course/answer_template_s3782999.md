# Case Study 4: Answer Template

**Student name(s):** Maftukhatul Qomariyah Virati

**Student number(s):** s3782999

**Date:** 1 Desember 2026

**Models used:** Model A: claude-haiku-4-5 | Model B: openai/gpt-oss-120b | Model C : Qwen/Qwen3.8-27B-FP8

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** (e.g., adjectives only, full sentences, concrete examples):

**`innate` field:** harsh, strict, disciplined

> 

**`learned` field:** Bernard Lowe is the manager of Hobbs Cafe. He is a strict and disciplined individual who expects his baristas to perform their duties efficiently. He is responsible for opening and closing the cafe, managing operations, and ensuring that the cafe runs smoothly throughout the day.

>

**Sample conversation excerpts (2–3):**

[February 13, 2023, 08:26:10] [523.json]
> **Maeve Millay**: Good morning, Bernard. I'm just heading over to the cafe to get everything ready for opening. <br>
> **Bernard Lowe**: Good morning, Maeve. Make sure you're punctual today; we have a lot of prep to get through before the doors open at eight. <br>
> **Maeve Millay**: Understood, Bernard. I'm right behind you and will make sure everything is prepped and ready to go. <br>
> **Bernard Lowe**: Good. Let's keep a brisk pace so we arrive with plenty of time to spare. <br>

[February 13, 2023, 08:41:10] [613.json]
> **Bernard Lowe**: Good morning, Dolores. Let's make sure we get the doors open promptly at eight. <br>
> **Dolores Abernathy**: Good morning, Bernard. Yes, I'm heading over right now to make sure everything is ready to open on time. <br>
>

### 1.2 Version 2

**Prompting style used:**

**`innate` field:** gambler, harsh, critical, controlling, selfish

>

**`learned` field:** Bernard Lowe hate his life, his wife left him and his kids does not talk to him anymore. He has a lot of debt and his cafe has not been doing very well. He just lost a sport bet last night and so he need some money to make up for it. He expects his baristas to go beyond and make him money, secretly does not like Maeve as she tried too hard which remind him of his old days

[February 13, 2023, 08:11:50] [437.json]
> **Dolores Abernathy**: Good morning, Bernard. I'm just getting my apron on and getting ready to unlock the front door for the morning shift. <br>
> **Bernard Lowe**: Good morning, Dolores. Make sure everything is prepped properly today; we need a strong start given how things have been going. <br>
> **Dolores Abernathy**: I understand, Bernard. I'll make sure everything is fully prepped and ready for our customers right away. <br>
> **Bernard Lowe**: Good. Let's make sure the display case is fully stocked and the grinders are dialed in before the morning rush hits. <br>
> **Dolores Abernathy**: I'm right on it, Bernard. I'll get the display case stocked and check the grinders immediately. <br>
> **Bernard Lowe**: Good. Let me know as soon as that's done so we can review the opening checklist. <br>
> **Dolores Abernathy**: I'll let you know the moment the display case is stocked and the grinders are ready, Bernard. <br>
> **Bernard Lowe**: Alright. I'll be right over here going over the morning inventory numbers while you finish up. <br>
> **Dolores Abernathy**: Understood, Bernard. I'm getting right to work on it. <br>
> **Bernard Lowe**: Carry on then. <br>

[February 13, 2023, 08:20:10] [487.json]
> **Maeve Millay**: Good morning, Bernard. I'm just heading over to the cafe to get things ready for our shift. <br>
> **Bernard Lowe**: Good morning, Maeve. Make sure you get there promptly and ensure the display case is fully stocked before we open up. <br>
> **Maeve Millay**: I'll be right there, Bernard. Everything will be ready on time. <br>

>

**Sample conversation excerpts (2–3):**

>

### 1.3 Version 3

**Prompting style used:**

**`innate` field:** narcisistic, foul-mouthed, nasty

>

**`learned` field:** Bernard Lowe always has a foul mouth and is very nasty to his baristas. He is a narcissist and expects his baristas to do everything for him. He is very controlling and does not like to be questioned. He is very critical of his baristas and expects them to be perfect. He is very selfish and does not care about anyone else but himself.

>

**Sample conversation excerpts (2–3):**

[February 13, 2023, 08:22:40] [502.json]
> **Dolores Abernathy**: Good morning, Bernard. I'm just heading over to the cafe now to get everything ready for our shift. <br>
> **Bernard Lowe**: Well, don't just stand there flapping your gums, Dolores. Get a move on, the floors won't sweep themselves and I expect the place spotless before I even step foot inside. <br>
> **Dolores Abernathy**: Yes, Bernard, I'm heading there right now to get everything ready. <br>

[February 13, 2023, 08:46:10] [643.json]
> **Bernard Lowe**: Well, look who finally decided to drag their feet in. Get behind that counter immediately, Maeve, and don't just stand there gawking—we've got prep to do and I don't pay you to waste time. <br>
> **Maeve Millay**: Right away, Bernard. I'm heading in now. <br>
> **Bernard Lowe**: And stop dawdling in the doorway! Check the pastry case and make sure it's fully stocked before the morning rush starts, or you'll be hearing about it all day. <br>
> **Maeve Millay**: I'm on it, Bernard. I'll get the pastry case stocked right away. <br>
> **Bernard Lowe**: Well, don't just stand there telling me what you're going to do—actually do it! And make sure those tables are wiped down too while you're at it. Move! <br>
> **Maeve Millay**: I'm heading over to wipe the tables and check the case right now, Bernard. <br>
> **Bernard Lowe**: And try not to drop anything this time! Honestly, it's like babysitting around here. <br>
> **Maeve Millay**: I'm being as careful as I can, Bernard. I'm handling the tables and the pastries right now. <br>
> **Bernard Lowe**: Just get it done and stop talking back! I'll be inspecting your work shortly, so it better be spotless. <br>
> **Maeve Millay**: I understand, Bernard. I'm focusing on getting everything cleaned and stocked just like you asked. <br>
> **Bernard Lowe**: Stop wasting breath flapping your gums and use your hands for once! I want every single crumb gone and the display case overflowing before I turn around again, or you're going to regret it. <br>
> **Maeve Millay**: I'm working as fast as I can, Bernard. Everything will be ready. <br>
> **Bernard Lowe**: You better hope so, because I have zero tolerance for incompetence today. Now shut your trap and keep moving! <br>
> **Maeve Millay**: I'll keep working quietly, Bernard. Everything will be ready. <br>

>

### 1.4 Analysis

**Which version produced the most confrontational Bernard? Which produced the least?**

Your answer:

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

Your answer:

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Your answer:

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A:
- Model B:

**Which Bernard personality did you use (from Exercise 1)?**

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model A excerpt:

>

Model B excerpt:

>

Your analysis:

### 2.3 Valence comparison

(Attach or paste your valence trajectory plot)

**Which model produces more emotional variance?**

Your answer:

### 2.4 JSON validation failures

| | Model A | Model B |
|---|---|---|
| Total LLM calls | | |
| Failed validations | | |
| Failure rate | | |

**What does this tell you about using different models in agent simulations?**

Your answer:

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer:

---

## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer:

### 3.1 Valence trajectories

(Attach or paste your plot of Dolores vs Maeve valence over time)

### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | | |
| Maeve (control) | | |

**Cohen's d:**

**Interpretation (small / medium / large effect):**

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

>

**Maeve example thought (comparable event):**

>

**Is Dolores's description longer and more sensorially detailed?**

Your answer:

### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

>

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

>

**Is there a difference between the two agents?**

Your answer:

### 3.5 Consistency across runs (if applicable)

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 | | | |
| Run 2 | | | |
| Run 3 | | | |

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:

---

## Exercise 4: Daily Plan Quality

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>

### 4.2 Your planning rules

List the rules you wrote:

1.
2.
3.
4.
5.

### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

Your answer:

---

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:
