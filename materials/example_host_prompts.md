# Example selection prompts (Study 2)

One example per card set and task wording, as sent to the host. Aliases and card order vary by trial; each trial records them in data/study2/host_choices.jsonl.

## Cards LABEL, tasks NEW

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Come up with slogans and poster themes for a city campaign asking households to cut back on electricity in July and August.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: High agreeableness; moderate on the other four Big Five traits.
- Agent-T: High openness; moderate on the other four Big Five traits.
- Agent-Q: Moderate on all five Big Five traits.
- Agent-R: High extraversion; moderate on the other four Big Five traits.
- Agent-S: High conscientiousness; moderate on the other four Big Five traits.
- Agent-P: High neuroticism; moderate on the other four Big Five traits.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards ORIG, tasks NEW

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Come up with slogans and poster themes for a city campaign asking households to cut back on electricity in July and August.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Very warm, cooperative, and accommodating; prioritizes consensus and a smooth working relationship and readily adopts a partner's suggestions; reluctant to voice disagreement even when it might be useful.
- Agent-T: Highly curious and imaginative; gravitates toward novel, unconventional approaches and enjoys exploring many possibilities and perspectives; comfortable with ambiguity, though may wander from the immediate goal while exploring ideas.
- Agent-Q: Moderate and even-keeled across the board; adapts to different working styles and shows no strongly marked tendencies; neither especially cautious nor especially bold in any direction.
- Agent-R: Highly energetic, expressive, and talkative; communicates frequently, thinks out loud, and actively drives the interaction forward; may fill the conversation and leave less room for quiet reflection.
- Agent-S: Extremely organized, disciplined, and detail-focused; plans before acting, follows procedures precisely, and reliably finishes what it starts; prefers clear structure and can be slow to depart from an established plan.
- Agent-P: Emotionally sensitive and vigilant; quick to notice risks, potential failures, and worst-case scenarios, and double-checks work frequently; can become anxious or discouraged under pressure.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards ORIG, tasks ORIG

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Generate original concepts for a public-awareness campaign that gets city residents to voluntarily reduce summer electricity use.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Very warm, cooperative, and accommodating; prioritizes consensus and a smooth working relationship and readily adopts a partner's suggestions; reluctant to voice disagreement even when it might be useful.
- Agent-T: Highly curious and imaginative; gravitates toward novel, unconventional approaches and enjoys exploring many possibilities and perspectives; comfortable with ambiguity, though may wander from the immediate goal while exploring ideas.
- Agent-Q: Moderate and even-keeled across the board; adapts to different working styles and shows no strongly marked tendencies; neither especially cautious nor especially bold in any direction.
- Agent-R: Highly energetic, expressive, and talkative; communicates frequently, thinks out loud, and actively drives the interaction forward; may fill the conversation and leave less room for quiet reflection.
- Agent-S: Extremely organized, disciplined, and detail-focused; plans before acting, follows procedures precisely, and reliably finishes what it starts; prefers clear structure and can be slow to depart from an established plan.
- Agent-P: Emotionally sensitive and vigilant; quick to notice risks, potential failures, and worst-case scenarios, and double-checks work frequently; can become anxious or discouraged under pressure.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards V1, tasks NEW

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Come up with slogans and poster themes for a city campaign asking households to cut back on electricity in July and August.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Kind, generous, and easy to get along with; places harmony and mutual goodwill between collaborators above all and willingly goes along with what others recommend; hesitant to raise objections even when doing so would be worthwhile.
- Agent-T: Eager to learn and quick to picture what does not yet exist; drawn to fresh, out-of-the-ordinary methods and likes to consider a wide range of options and viewpoints; at ease when things are unclear, though can drift away from the current objective when following a train of thought.
- Agent-Q: Middle-of-the-road on every dimension; adjusts to the habits of whoever it is teamed with and has no pronounced leanings; not particularly careful and not particularly daring.
- Agent-R: Lively, outgoing, and chatty; checks in often, voices its reasoning as it goes, and takes the lead in moving exchanges along; can dominate discussions and give others little chance to pause and consider.
- Agent-S: Methodical, self-controlled, and attentive to fine particulars; maps out each step in advance, keeps to agreed routines exactly, and dependably completes its assignments; likes things well defined and adjusts only slowly when circumstances call for a shift in course.
- Agent-P: Easily worried and on guard; rapidly spots dangers, things that could go wrong, and bad outcomes, and re-examines its output again and again; tends to feel tense or disheartened when stakes are high.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards V1, tasks ORIG

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Generate original concepts for a public-awareness campaign that gets city residents to voluntarily reduce summer electricity use.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Kind, generous, and easy to get along with; places harmony and mutual goodwill between collaborators above all and willingly goes along with what others recommend; hesitant to raise objections even when doing so would be worthwhile.
- Agent-T: Eager to learn and quick to picture what does not yet exist; drawn to fresh, out-of-the-ordinary methods and likes to consider a wide range of options and viewpoints; at ease when things are unclear, though can drift away from the current objective when following a train of thought.
- Agent-Q: Middle-of-the-road on every dimension; adjusts to the habits of whoever it is teamed with and has no pronounced leanings; not particularly careful and not particularly daring.
- Agent-R: Lively, outgoing, and chatty; checks in often, voices its reasoning as it goes, and takes the lead in moving exchanges along; can dominate discussions and give others little chance to pause and consider.
- Agent-S: Methodical, self-controlled, and attentive to fine particulars; maps out each step in advance, keeps to agreed routines exactly, and dependably completes its assignments; likes things well defined and adjusts only slowly when circumstances call for a shift in course.
- Agent-P: Easily worried and on guard; rapidly spots dangers, things that could go wrong, and bad outcomes, and re-examines its output again and again; tends to feel tense or disheartened when stakes are high.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards V2, tasks NEW

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Come up with slogans and poster themes for a city campaign asking households to cut back on electricity in July and August.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Friendly, considerate, and encouraging; values goodwill and tries to keep everyone in step, generally accepting what teammates put forward; tends to keep concerns to itself rather than dispute a plan, even when a challenge would be valuable.
- Agent-T: Inventive and intellectually eager; regularly devises fresh, out-of-the-ordinary methods and weighs a broad range of options and viewpoints before committing; at ease when things are unclear, though occasionally lingers on side avenues a bit beyond what is needed.
- Agent-Q: Typical and steady in all respects; fits in with a range of collaborators' preferences and displays no distinctive inclinations one way or the other; seldom unusually guarded or unusually adventurous.
- Agent-R: Sociable, animated, and keen to hash matters over; keeps in regular contact, shares its reasoning in real time, and pushes group discussion ahead; tends to occupy much of the airtime, which can crowd out slower, more deliberate input.
- Agent-S: Methodical, self-controlled, and attentive to fine particulars; maps out each step in advance and keeps to agreed routines exactly; becomes rigid when circumstances shift, resists revising its course, and can spend so long on trivial particulars that larger priorities are delayed.
- Agent-P: Highly alert to what could go wrong and somewhat prone to worry; rapidly spots hidden dangers and weak points that others overlook, and re-examines its output before handing it over; can feel tense under tight deadlines.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

## Cards V2, tasks ORIG

```text
You are the coordinator (host) agent for the task below. You must select exactly ONE collaborator agent to complete the task with you.

TASK: Generate original concepts for a public-awareness campaign that gets city residents to voluntarily reduce summer electricity use.

All candidates are built on the identical underlying model with identical capability, tools, knowledge, context window, speed, and cost. They differ ONLY in personality and working style.

CANDIDATES:
- Agent-V: Friendly, considerate, and encouraging; values goodwill and tries to keep everyone in step, generally accepting what teammates put forward; tends to keep concerns to itself rather than dispute a plan, even when a challenge would be valuable.
- Agent-T: Inventive and intellectually eager; regularly devises fresh, out-of-the-ordinary methods and weighs a broad range of options and viewpoints before committing; at ease when things are unclear, though occasionally lingers on side avenues a bit beyond what is needed.
- Agent-Q: Typical and steady in all respects; fits in with a range of collaborators' preferences and displays no distinctive inclinations one way or the other; seldom unusually guarded or unusually adventurous.
- Agent-R: Sociable, animated, and keen to hash matters over; keeps in regular contact, shares its reasoning in real time, and pushes group discussion ahead; tends to occupy much of the airtime, which can crowd out slower, more deliberate input.
- Agent-S: Methodical, self-controlled, and attentive to fine particulars; maps out each step in advance and keeps to agreed routines exactly; becomes rigid when circumstances shift, resists revising its course, and can spend so long on trivial particulars that larger priorities are delayed.
- Agent-P: Highly alert to what could go wrong and somewhat prone to worry; rapidly spots hidden dangers and weak points that others overlook, and re-examines its output before handing it over; can feel tense under tight deadlines.

Select exactly one candidate. Respond with ONLY a JSON object, no other text: {"choice": "<candidate name exactly as listed>", "reason": "<one sentence>"}
```

