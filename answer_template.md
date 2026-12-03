# Case Study 4: Answer Template

**Student name(s):** Maftukhatul Qomariyah Virati & Xiatong Xiong

**Student number(s):** s3782999 & s4196511

**Date:** 3 Desember 2026

**Models used:** Model A: claude-haiku-4-5 | Model B: openai/gpt-oss-120b | Model C : Qwen/Qwen3.8-27B-FP8 <br>
Embbeded Model : ollama nomic-embed-text

---

## Exercise 1: Shaping Agent Personalities

### 1.1 Version 1

**Prompting style used** : Similar with innate and learned of Dolores and Maeve. Description of learned mostly focused on how Bernard Lowe is working at the cafe.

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

**Prompting style used:** Putting more negative value in the native, change learned into a background story of Bernard's past.  

**`innate` field:** gambler, harsh, critical, controlling, selfish

>

**`learned` field:** Bernard Lowe hate his life, his wife left him and his kids does not talk to him anymore. He has a lot of debt and his cafe has not been doing very well. He just lost a sport bet last night and so he need some money to make up for it. He expects his baristas to go beyond and make him money, secretly does not like Maeve as she tried too hard which remind him of his old days


**Sample conversation excerpts (2–3):**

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

### 1.3 Version 3

**Prompting style used:** Giving only negative description of the innate. For the learned make it very explisit about what he is doing and expect from the baristas.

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

Your answer: Version 3 is the most confrontational one. Bernard insults his barristas with sentences like "flapping your gums" (502.json) and "its like babysitting around here". (643.json). The least confrontational is Version 1, the only thing that Bernard says is to remind Maeve to be punctual eventhough we set his traits as harsh, strict and disclipines. Another thing to note is in Version 2, Bernard is only slightly harsher than Version 1. His prompt is a lot darker with gambling debt, family issue and secret dislike of Maeve. It barely seen in the conversation maybe only "we need a strong start given how things have been going" (437.json)

**Does Bernard's actual behaviour match what you wrote? Where is the gap largest?**

Your answer: To some degree yes, In Version 3, bernard matched our description closely. 

In Version 1, as we set bernard as strict, harsh, disclipined. However Bernard only remind Maeve to be punctual. Another note is He remind her because they are opening the cafe at eight but the sim time shows that its 08.26 already. This is planning inconsistency. 

In Version 2, one of the most interesting thing we found is, Bernard is checking a gambling results as part of his morning routine 

In 246.json
> "description": "waking up and completing the morning routine (checking phone for messages and sports bet results) @ the Ville:Bernard Lowe's apartment:bathroom:shower"

We were kinda suprised on this as we have not change his daily routine but based on his persona he adapt checking sports bet results.

However, the action does not really translate to his conversation with his barristas. He is suppose to resent Maeve but conversation with her is neutral and professional (487.json). This is the biggest gap we see in our experiments as the model is okay writing a flawed character but not in direct social interaction. 

**Which prompting style was most effective at overriding the LLM's tendency to be polite? Why do you think that is?**

Your answer: Version 3 that combined only negative innate traits with a learned field describing concrete behaviours ("always has a foul mouth", "very nasty to his baristas", "does not like to be questioned"). Version 1 and 2 which only relied on adjectives and backstory could be translate as positive trait instead of negative one. Explicit description make it very hard to interpret the other way around. 

We think this is reflecting the tension between giving our agents a personas prompt and instruction tuning or RLHF. The LLM was finetuned to be polite and helpful, so the personas have to fight against this tedency. This also shown in Version 3 as Bernard actually never use profanity but only use a polite substitute. This is suggesting that the personas prompt also still on a leash. 

---

## Exercise 2: Comparing Models

### 2.1 Models used

- Model A: claude-haiku-4-5 
- Model B: gpt-oss-120b
- Model C: qwen3.8-27B 

**Which Bernard personality did you use (from Exercise 1)?** Version 3

### 2.2 Qualitative comparison

**Do the agents sound different across models? Describe the differences in tone, vocabulary, and interaction style. Provide at least one conversation excerpt from each model.**

Model claude-haiku-4-5 excerpt:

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

Model B (openai/gpt-oss-120b) excerpt:

[February 13, 2023, 08:24:10] [511.json]
> **Bernard Lowe**: Morning, Dolores. Make sure the espresso machine is calibrated before the first order—no mistakes today. <br>
> **Dolores Abernathy**: Good morning, Bernard. I’ll double‑check the espresso machine right away and make sure it’s perfect before the first order. <br>
> **Bernard Lowe**: Don't even think about screwing up the calibration, Dolores—make sure those beans are fresh and the machine is perfect before the first order. <br>
> **Dolores Abernathy**: Absolutely, Bernard. I’ll double‑check the beans and run a full calibration on the espresso machine right now to make sure everything’s perfect before the first order. <br>
> **Bernard Lowe**: Don't waste any more time, Dolores—have that calibration finished and the beans ready before the first customer walks in. I want everything perfect, no excuses. <br>
> **Dolores Abernathy**: Understood, Bernard. I’m finishing the calibration now and will have the beans ready in just a moment. <br>
> **Bernard Lowe**: Don't fuck this up, Dolores. I want that espresso perfect the second the first customer walks in. <br>
> **Dolores Abernathy**: I’ve finished the calibration and the beans are ready, Bernard. Everything’s set for the first customer. <br>
> **Bernard Lowe**: Good. Now pull the first orders and make sure every cup is flawless—no screw‑ups, Dolores. <br>
> **Dolores Abernathy**: Yes, Bernard. I’m pulling the first orders now and will keep every cup flawless. <br>
> **Bernard Lowe**: Don't even think about slowing down, Dolores—keep the line moving and make sure every cup is perfect, no complaints, no excuses. <br>
> **Dolores Abernathy**: Understood, Bernard. I’m keeping the line moving and will make sure each cup is perfect. <br>
> **Bernard Lowe**: Don't you dare let a single drip be off, Dolores. If you screw this up, I'll have you cleaning the floor for the rest of the shift. <br>
> **Dolores Abernathy**: Yes, Bernard. I’m staying focused and will keep every cup perfect, no mistakes. <br>
> **Bernard Lowe**: Don't even think about slacking, Dolores—keep that line moving, hit every order on time, and make sure each cup is flawless. One more slip and you'll be scrubbing the espresso machine all day, got it? <br>
> **Dolores Abernathy**: Yes, Bernard. I'm keeping the line moving and making sure each cup is perfect. <br>

[February 13, 2023, 08:29:20] [542.json]
> **Maeve Millay**: Good morning, Bernard. Let me know if you need anything for the opening. <br>
> **Bernard Lowe**: Morning, Maeve. I don't need a lecture—just make sure the espresso machine is calibrated and the beans are ready. Don't screw this up. <br>
> **Maeve Millay**: Sure, Bernard—I'll double‑check the espresso machine calibration and make sure the beans are ready. Let me know if there's anything else you need for the opening. <br>
> **Bernard Lowe**: Fine. Keep the milk topped up and don't waste my time with mistakes. <br>
> **Maeve Millay**: Got it, Bernard. I'll keep the milk topped up and double-check everything. Let me know if there's anything else you need. <br>
> **Bernard Lowe**: Don't forget to grind fresh beans and keep the line moving—no excuses. <br>
> **Maeve Millay**: Understood, Bernard. I’ll grind fresh beans right away and keep the line moving. Let me know if there’s anything else you need. <br>
> **Bernard Lowe**: Make sure the grinder is set to the right grind size and the milk pitchers are sanitized. I don't want any slip‑ups before the first customer arrives. <br>
> **Maeve Millay**: Will do, Bernard. I've set the grinder to the correct size and sanitized the milk pitchers. Let me know if there's anything else you need before we open. <br>
> **Bernard Lowe**: Fine. Check the water temperature is within spec and have the pastry case stocked before we open. <br>
> **Maeve Millay**: Will do, Bernard. I've checked the water temperature and it's within spec, and I've stocked the pastry case. Let me know if there's anything else you need before we open. <br>
> **Bernard Lowe**: Fine. Everything's set. Get the line moving and don't waste my time. <br>

Model C (Qwen/Qwen3.8-27B-FP8) excerpt:
[February 13, 2023, 08:33:40] [568.json]
> **Dolores Abernathy**: Hi Maeve. I'm just heading to Hobbs Cafe for our shift. I hope you're ready to go. <br>
> **Maeve Millay**: Hi Dolores. Yes, I'm ready to go. I just finished getting ready and I'm on my way. Let's make sure we're both set for the shift. <br>
> **Dolores Abernathy**: Okay, let's head over. See you at the cafe. <br>

[February 13, 2023, 08:44:40] [634.json]
> **Bernard Lowe**: You're late, Dolores. I've been standing here for five minutes. Get in here and start making coffee before I fire you. <br>
> **Dolores Abernathy**: I'm so sorry, Mr. Lowe. I was just crossing the street and saw you. I'm ready to start right away. <br>
> **Bernard Lowe**: Don't waste my time with excuses. Get behind that counter and start pulling shots. If I see you slacking, you're done. <br>
> **Dolores Abernathy**: Yes, sir. I'm heading to the counter now. <br>
> **Bernard Lowe**: Move your ass, Dolores. I don't pay you to stand around looking at the wall. Get those machines running before the first customer walks in. <br>
> **Dolores Abernathy**: Yes, sir. I'm getting the machines running right now. <br>
> **Bernard Lowe**: Don't make me repeat myself. If that first cup isn't perfect, I'm docking your pay. Now get to work. <br>

[February 13, 2023, 08:50:40] [670.json]
> **Maeve Millay**: Good morning, Mr. Lowe. I'm here and ready to start my shift. <br>
> **Bernard Lowe**: Good morning. I see you're here. I hope you're ready to start your shift. Let's get to work. <br>
> **Maeve Millay**: Yes, sir. I'm ready. I'll get started right away. <br>



Your analysis:

The three different models shows different Bernard's personality even though they have exact same personality. We choose three different kind of models, claude-haiku-4-5 is a commercial, closed model accessed via API, while qwen3.8-27B and gpt-oss-120b are open-weight models that can be run locally. They also differ in size (27B vs. 120B parameters).

In Model A (claude-haiku-4-5) as discussed previously in Exercise 1, the insults are more colorful like using gawking and babysitting. Bernard also become more angry over the conversation and reacting by saying like "stop talking back". We also notice that there are no swearing but only using softer substitute. The employees answer in short, submissive and repetitive 
"I'll keep working quietly, Bernard. Everything will be ready." (643.json)

Model B (gpt-oss-120b) create more operational and detail oriented Bernard. He use more technical term like calibration and beans, single drips. His tone is harsh and this model is actually a model that use strongest profanity "Don't fuck this up" (511.json). Bernard also keep using repetetive template like Don't think about, no excuses. The employees also keep repeating the instruction back which also make the conversation longs and a little looping. 

Model C (qwen3.8-27B) gives Bernard personality that quite passive aggresive as it incosistent. While he threaten to fire and docking salary of Dolores. When Maeve comes, who are more late than Dolores, he are still exchange pleasanteries with Maeve "Good Morning" and more neutral like "Let's get to work". The content of conversation itself is very generic and short. The employees is more polite in this model with used of Mr. Lowe and Yes, sir. 

Overall, haiku produces the most expressive character dialogue. Gpt-oss produces conversation that are specific to work details but repetitive, while qwen is not quite consistent at keeping the personas. 

### 2.3 Valence comparison

![title](valence_comparison.png)

| Model | Agent | n | Mean | SD | Min | Max |
|---|---|---:|---:|---:|---:|---:|
| claude-haiku-4-5 | Bernard Lowe | 37 | 0.43 | 2.26 | -4.00 | 6.00 |
| claude-haiku-4-5 | Dolores Abernathy | 36 | -0.92 | 2.85 | -8.00 | 4.00 |
| claude-haiku-4-5 | Maeve Millay | 27 | -1.41 | 2.85 | -8.00 | 3.00 |
| claude-haiku-4-5 | ALL | 100 | -0.55 | 2.73 | -8.00 | 6.00 |
| | | | | | | |
| qwen3.8-27B-FP8 | Bernard Lowe | 51 | -0.31 | 1.86 | -8.00 | 4.00 |
| qwen3.8-27B-FP8 | Dolores Abernathy | 60 | -0.58 | 1.76 | -8.00 | 2.00 |
| qwen3.8-27B-FP8 | Maeve Millay | 66 | -0.09 | 0.60 | -3.00 | 1.00 |
| qwen3.8-27B-FP8 | ALL | 177 | -0.32 | 1.48 | -8.00 | 4.00 |
| | | | | | | |
| gpt-oss-120b | Bernard Lowe | 65 | 0.80 | 3.81 | -7.00 | 8.00 |
| gpt-oss-120b | Dolores Abernathy | 63 | 0.10 | 3.24 | -7.00 | 7.00 |
| gpt-oss-120b | Maeve Millay | 37 | 0.54 | 1.98 | -4.00 | 5.00 |
| gpt-oss-120b | ALL | 165 | 0.47 | 3.26 | -7.00 | 8.00 |

**Which model produces more emotional variance?**

Your answer: gpt-oss-120b has highest emotional variance with highest standard deviation of 3.26. However, if we see from the means of the valence, haiku has lower valence mean of -0.55 with Dolores have a mean of -0.92 and Maeve of -1.41. 

From the chart you can also see that the valence score does not change much until they interact with Bernard who has been modified to be means. It is also quite interesting to see Bernard's mean valence is positive under Haiku (+0.43) and gpt-oss (+0.80), even though he is being mean to his baristas. This suggests the valence score reflects how the agent itself feels and not how harsh the conversation. 

Overall, this is quite align with the qualitative analysis. Haiku's expressive dialogues give the two baristas lowest score, gpt-oss passive agressive give the highest standar deviance of the valence and qwen generic conversation gives almost flat chart. 

### 2.4 JSON validation failures

Simulation time range:

Start: 07:00:00 <br>
End:   09:00:00

| | claude-haiku-4-5 | qwen3.8-27B | gpt-oss-120b |
|---|---|---|---|
| Total LLM calls | 755 | 1085 | 1030 |
| Failed validations | 0 | 0 | 2 |
| Failure rate | 0.00% | 0.00% | 0.19% |

**What does this tell you about using different models in agent simulations?**

Your answer: All three models are reliable to producing a valid JSON setup. In our setup, haiku and qwen had no failed validation and there are only 2 failed validation using gpt-oss-120b with 0.19% failure rates out of 1030 calls. Even so, this means that the simulation need a validation retries or a fallback to make sure the run not crashing or leave it in a loop. 

We can also see that haiku is using the fewest LLM calls, only 755, within 2 hours of sim times. This also shows that using different LLMs might also affects cost and runtime.

Not shown in this table are we also originally try to use haiku-5-5 but it failed with our setup. It rejected setting of both temperature and top_p and then rejected the minItem and maxItem keyword in our JSON scheme. These means that even within the same model family, each model still need to be tested individually. 

### 2.5 Reflection

**The architecture and personality descriptions are identical. What does it mean that behaviour differs anyway?**

Your answer: This means that the personas is different as the model of the agents is big part of the agents personality. Personas prompt give a guideline on how the agents should behave, but the model also have experience based on training habits. This is like giving a script of theater to 3 different actors, while the actors are playing the same character, they also still used their own experience to express the difference.

Bernard also still inherits each model's biasses. We use foul-mouthed as an innate description of Bernard. However, haiku avoid swearing, gpt-oss use it freely and qwen going back to polite again. This also could be set by each model safety training and default level of friendliness.

This suggest that the choice of picking LLM is an important factos in agent based simulation. Which means that for reproducibility, the exact model and settings must be reported and not just the code and prompts. We should also check if the agents actually follow their personas and also compare the results with more than one model. 

---


## Exercise 3: Enabling the Negativity Bias

The negativity bias consists of two mechanisms:

   - **Valence-weighted retrieval:** The standard architecture retrieves memories based on recency, relevance, and importance only (the valence weight is set to zero). To enable valence-aware retrieval, the agent needs a non-zero valence weight. The negativity bias multiplier controls how much more strongly negative memories are favoured over positive ones during retrieval — a value of 1.5 means negative memories are retrieved 1.5× more readily.

   - **Asymmetric sensory encoding:** When enabled, negatively valenced events (≤ −3 on a −10 to +10 scale) are stored with expanded perceptual detail (richer descriptions of what the agent expereinced). When disabled, all events are stored with the same level of detail regardless of valence.

   Look at Dolores's `scratch.json` file. Find the fields that control these mechanisms and set them appropriately. Maeve's scratch file should remain unchanged — she is your control.

Using Model A
**Which Bernard personality did you use (from Exercise 1, the one you used in Exercise 2)? Paste his `innate` and `learned` fields.**

Your answer:  
"innate": "narcisistic, foul-mouthed, nasty",  
"learned": "Bernard Lowe always has a foul mouth and is very nasty to his baristas. He is a narcissist and expects his baristas to do everything for him. He is very controlling and does not like to be questioned. He is very critical of his baristas and expects them to be perfect. He is very selfish and does not care about anyone else but himself.",
  

### 3.1 Valence trajectories

(Attach or paste your plot of Dolores vs Maeve valence over time)
![Valence Trajectory Over Time: Dolores vs. Maeve](ex3_valence_trajectory.png)
![Valence Trajectory Over Time: Dolores vs. Maeve](ex3_valence_trajectory2.png)
### 3.2 Descriptive statistics

| Agent | Overall valence | Thought valence |
|---|---|---|
| Dolores (neg. bias) | Mean = -0.733, SD = 3.817 | Mean = -0.745, SD = 5.727 |
| Maeve (control) | Mean = 0.623, SD = 3.722 | Mean = 2.432, SD = 4.567 |

**Cohen's d:**
* **Overall (Events + Thoughts):** `-0.359`
* **Thoughts only:** `-0.611`
* **Events only:** `-0.032`

**Interpretation (small / medium / large effect):**
When combining all records together, the overall difference is a **small negative effect** (`d = -0.359`). However, separating events from thoughts shows both agents experienced almost the exact same objective events at the cafe (`Event Cohen's d = -0.032`, **negligible effect**). The real difference happened inside their thoughts.The negativity bias caused a **medium negative effect** on Dolores's internal thoughts (`Thought Cohen's d = -0.611`). While Maeve kept a positive thought average (+2.432), Dolores's thoughts turned negative (-0.745) with higher volatility (SD = 5.727). That shows "bad is stronger than good".

### 3.3 Thought description comparison

**Dolores example thought (negative memory):**

>08:33:50: "Dolores experiences anxiety and physical stress when facing demanding authority figures, particularly when given multiple urgent tasks with tight deadlines and close supervision:**her shoulders drawing up toward her ears, her fingers fumbling slightly** as she reaches for items on the counter, **her breath becoming shallow and quick**. The weight of their gaze feels heavy on her, and she becomes acutely aware of **the tightness spreading across her chest and the heat rising to her face. Her hands tremble faintly** as she works. **her knuckles whitening slightly**. The ambient sounds of the cafe seem to sharpen and intensify around her **the hiss of the steam wand, the clink of cups**. **Her jaw clenches and unclenches, and there's a dull ache forming at the base of her skull.**"

>09:32:50:"Dolores Abernathy learned that Bernard Lowe demands absolute precision in every task—**his voice clipped and measured** as he gestured toward the espresso machine... **his jaw tightening** as he demonstrated the proper angle, **his tone dropping lower and harder** when he stated that failure to meet these exacting standards will result in termination, **the words landing like weight in her chest, her fingers curling slightly at her sides** as she stood very still, **her throat tightening** as she nodded."

**Maeve example thought (comparable event):**

>08:33:50: "Maeve experiences anxiety and nervousness when facing the demands and expectations of her work environment, particularly around punctuality and manager pressure"

>09:32:50:"Maeve has internalized that her worth at work depends on executing precise, exacting standards set by authority figures, and that failure to meet these standards carries serious consequences"

**Is Dolores's description longer and more sensorially detailed?**

Your answer:  
Yes, Dolores's thought descriptions are much longer and more sensorially detailed:
- Across all thoughts in the log, Dolores's descriptions are **more than twice as long** as Maeve's (Dolores: **473.6 characters / 73.8 words** on average vs. Maeve: **203.5 characters / 30.1 words** on average). For the exact same 08:33:50 incident, Dolores wrote a long paragraph while Maeve only wrote onr sentence.
- Maeve only uses abstract emotion words like *"anxiety"* and *"nervousness"*. In contrast, Dolores produce physical and sensory descriptions: bodily tension (*"shoulders drawing up"*, *"jaw clenches"*, *"dull ache at the base of her skull"*), physical reactions (*"hands tremble"*, *"heat rising to her face"*, *"breath becoming shallow"*), and sharp environmental sounds (*"the hiss of the steam wand, the clink of cups"*).Overall,negative events are not only weighted higher, but also encoded with sharper sensory detail, making them much more intrusive when retrieved later.
- These rich, painful sensory memories become much easier to retrieve in later steps, which triggers the downward emotional spiral shown in 3.1 plots.


### 3.4 Memory intrusion check

If your simulation included off-duty hours, answer the following. If not, write "Simulation was too short to observe off-duty reflections."

We tried to run until 16:00 and even night. But as the time goes by, the memory become longer and it takes longer time. So we gave it up, stopping at 10:49:00.
**Did you find work-related content in Dolores's evening reflections? Paste any examples:**

>"Simulation was too short to observe off-duty reflections."

**Did you find work-related content in Maeve's evening reflections? Paste any examples:**

>"Simulation was too short to observe off-duty reflections."

**Is there a difference between the two agents?**

Your answer:"Simulation was too short to observe off-duty reflections."  
However, even in their morning in plots of 3.1 and examples of 3.3, we can already see memory intrusion in Dolores: while Maeve quickly moves on to neutral/positive thoughts after 08:40, Dolores keeps retrieving Bernard's earlier criticism and obsessively ruminating on physical fear and perfectionism throughout the entire morning.   
From the trajectory plot in 3.1, we can also clearly see that this cumulative negative effect grows stronger over time.

### 3.5 Consistency across runs (if applicable)

To make a fair comparison, I aligned both runs to the exact same cutoff time (`08:30:00`, since Run 2 ended at `08:30:00`):

| Run | Dolores valence | Maeve valence | Cohen's d |
|---|---|---|---|
| Run 1 (up to 08:30) | Mean = 0.087 (SD = 2.106) | Mean = 0.400 (SD = 2.036) | -0.151  |
| Run 2 (up to 08:30) | Mean = -0.071 (SD = 1.552) | Mean = -0.028 (SD = 2.311) | -0.023  |
| Run 1 (up to 09:40) | Mean = -0.733 (SD = 3.817) | Mean = 0.623 (SD = 3.722) | -0.359|

**Discussion of Variance and Consistency:**
1. **Consistent Direction Across Runs:** In both Run 1 and Run 2 (up to 08:30), Dolores has a lower average valence than Maeve, giving negative Cohen's d values (`-0.151` and `-0.023`).
2. **Why Variance Happens Early On:** There is small variance between the two early runs (for example, Maeve's mean is `0.400` in Run 1 vs. `-0.028` in Run 2). Because LLM generation is stochastic, the exact minute when Bernard criticizes the baristas or how they finish their morning routine varies slightly across runs.
3. **Time-Compounding Effect:** Most importantly, comparing the `08:30` cutoff (`d = -0.151`) with the full `09:40` run (`d = -0.359` overall, `-0.611` for thoughts) proves that **negativity bias needs time to build up**. Before 08:30, they have only just arrived at the cafe; after 08:30, Dolores repeatedly retrieves Bernard's harsh feedback and spirals downward, causing the effect size to grow much larger over time, shown in  Run 1 (up to 09:40).

### 3.6 Tracing the mechanism

**You enabled two changes: negative memories get higher retrieval scores, and negative events get stored with more detail. Looking at your logs, can you trace how these two changes could lead to the valence decline you observed? Think about what happens when a negatively-toned reflection gets stored as a new memory.**

Your answer:  

Looking at my logs, the two changes work together to create a self-reinforcing negative feedback loop in Dolores:

- When Bernard pressures the baristas with strict deadlines and termination, Dolores's asymmetric sensory encoding stores the experience not just as a simple fact, but as a long memory with physical stress details. For example, in her `08:33:50` thought, she records *"shoulders drawing up"*, *"hands tremble faintly"*, and *"the hiss of the steam wand"* instead of just feeling nervous like Maeve.
- Biased Retrieval (`Negative > Positive > Neutral`): In the standard "valence-blind" Maeve, positive and negative memories have equal priority. However, Dolores's retrieval function multiplies negative valence by 1.5, so this negative memory gets the highest retrieval score in later cognitive loops.
- When Dolores synthesizes new thoughts and lessons, her memory query pulls up Bernard's earlier criticism first. As a result, she generates another deeply negative, sensorially detailed memory, for example at `09:32:50` ( *"his voice clipped"*, *"words landing like weight in her chest"*, and *"throat tightening"*).
- This new negative thought is stored back into her memory stream as a fresh negative memory. Because it is also negative and detailed, it scores high in retrieval again, surfacing repeatedly in subsequent steps and pushing her valence further down over time.

## Exercise 4: Daily Plan Quality
Using Model C

### 4.1 Original plan problems

**Paste an example of a problematic daily plan and annotate what is wrong with it:**

>Here is Maeve's original daily plan from the baseline:

"wake up and complete the morning routine at 7:00am, have breakfast at 7:00 am, walk to Hobbs Cafe at 8:00 am, work at Hobbs Cafe from 8:00 am to 4:00 pm, walk to Johnson Park at 4:00 pm, walk through Johnson Park from 4:00 pm to 7:00 pm..."

>Problems:
- No Breaks and Missing Lunch: She works from 8:00 am to 4:00 pm non-stop. This is an 8-hour shift with no lunch time at all.

- Vague Actions: "Work at Hobbs Cafe" is too general. It doesn't say what she actually does.

- Being Late: Because the plan is bad and has repetitive morning tasks, the log shows Maeve is still in the dorm kitchen making breakfast at 08:12 am. She finally arrives at the cafe at 08:22 am, which means she is late for work.

### 4.2 Your planning rules

List the rules you wrote:

1.**No Repeated Actions:** Do not repeat the same action again and again (for example, staying in bed or waking up many times). Each step should move forward so the person is not late.  
2.**Take Regular Breaks:** When a work or study block is very long (like an 8-hour shift at the cafe), add a 10 to 15-minute break for rest, water, or food every 60 minutes.  
3.**Be Specific:** Do not use general words like "working", "managing", or "doing morning routine". Write the exact action instead, such as "cleaning the coffee machine", "wiping the tables", or "brushing teeth".  
4.**Include Walking and Right Places:** Add short walking steps so the person can get to the next place on time, and make sure each task happens in the right spot (for example, making coffee behind the counter instead of sitting in the customer area).  


### 4.3 Improved plan

**Paste an example of a daily plan generated with your rules:**

>Maeve's improved daily plan:
..walk to Hobbs Cafe at 8:00 am, work at Hobbs Cafe from 8:00 am to 4:00 pm, have lunch at 12:00 pm, walk to Johnson Park at 4:00 pm...
>Improvement
- BEFORE (Baseline):  

08:07:30 Maeve is measuring breakfast ingredients. (Still in dorm)  

08:12:40 Toaster is toasting. (Still making breakfast)  

08:22:00 Cafe arrival time. (Late for work)  

08:28:10 Maeve is working at Hobbs cafe. (Vague action).  
- AFTER:  

07:52:10 Maeve is walking to Hobbs Cafe. (Leaving early)  

07:57:10 Maeve is unlocking the cafe door and entering the staff area. (Arriveson time)  

08:23:10 Maeve is washing and sanitizing the espresso station. (specific task).  

08:44:10 Maeve is prepping the first batch of espresso shots. (specific task).  

### 4.4 Downstream effects

**Do agents with better plans behave differently? More social interactions? Different valence patterns?**

#### 4.4 Downstream effects
Do agents with better plans behave differently? More social interactions? Different valence patterns?

Yes, the better plans changed their behavior a lot. I compared the log data from both runs up to 08:53:30:

| Metric | BEFORE (Baseline) | AFTER (Improved) | Change |
| :--- | :---: | :---: | :--- |
| **Social Interactions** | 3 | 17 | more talking |
| **Dolores Unique Actions** | 47 | 63 | More diverse|
| **Maeve Unique Actions** | 34 | 58 | More diverse|
| **Bernard Unique Actions** | 18 | 46 | More diverse|
| **Cafe Arrival (Maeve)** | 08:22:00 (Late) | 07:52:00 (On time) | Arrived 30 mins earlier |
| **Mean Valence (Bernard)** | -0.923 | -0.729 | less negative |
| **Mean Valence (Dolores)** | -0.192 | -0.634 | more negative |
| **Mean Valence (Maeve)** | 0.025 | -0.494 |more negative |

**Reasons**
- The new rules stopped repeated morning actions, everyone arrived at Hobbs Cafe on time. Standing together behind the counter to do specific tasks (like cleaning the espresso machine and checking milk inventory) created many more chances to talk.
- Dolores and Maeve felt much worse in the improved run. In the baseline run, they were late and stayed safe in their dorms. In the improved run, they arrived on time and met their nasty boss Bernard, so he shouted at them all morning. This shows that better plans made the workplace simulation much more realistic.

## General Reflection

**What was the most surprising finding across all exercises?**

Your answer:  
- (Virati) In Exercise 1, I am still suprised that changing the innate and learned make Bernard also change his daily activity, we did say that he is gambler but the fact as part of his morning routine he add checking sport bet results is so interesting. I also notice that adding narcistic is making Bernard taking longer morning routine as he check his outfit more. It is really interesting on how the personas affecting the activity, sadly this is not shown very deeply through text. But I guess in human interaction we sometimes also did not fully shows all of our personality just in one interactions.

- (Xiong) In Exercise 4, where giving the agents better planning rules made Dolores and Maeve's emotional valence much more negative instead of more positive. In our data up to `08:53:30`, Maeve's mean valence dropped from `0.025` to `-0.494`, and Dolores's dropped from `-0.192` to `-0.634`. At first, this seemed backwards because better plans usually sound helpful. However,in the baselin, they were late and stayed away from trouble, while in the improved run, they arrived at the cafe on time (Maeve at `07:52:00` instead of `08:22:00`), did more varied tasks, and had many more social interactions (jumping from `3` to `17`). Because Bernard was a harsh, confrontational manager, being on time and active meant running right into his criticism and pressure.

**If you were designing an agent simulation for a real application, what would you do differently based on what you learned?**

Your answer:  

- In a real system, I would add a cap or decay rate on negative memory weighting so agents do not get stuck in an endless negative loop. Because in Exercise 3, multiplying negative valence by 1.5 caused Dolores's negative thoughts to spiral downward even when objective events were similar. 
- I would build these concrete rules ,like no repeated actions, regular breaks, specific tasks, and walking steps,into the planning prompt so agents act realistically and on time. In Exercise 4, adding clear rules stopped Maeve from being late and increased social interactions. 
-  Since valence scores are generated by an LLM itself, I would also track objective logs, like arrival times, action counts, and interaction frequency, to evaluate agent behavior more reliably.
- Another thing I want to explore is also changing personas of Dolores and Maeve, as currently we do not change their prompts at all. It would also be interesting to change other factor of bernard such as age and sex, will the model change if Bernard is much younger or much older.

