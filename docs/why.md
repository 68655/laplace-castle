# 🏰 Why Laplace Castle

## 👾 The final boss of agent memory

A chat window is short-term memory. It fills up, gets summarised and ends. The
hard part of working with agents, the final boss, is making what you learned
survive into the next session and the next tool.

A castle is a good picture for it: many rooms, each with one purpose, one front
door (`wiki/index.md`), and a boardroom where you make the calls.

## 🧠 Four kinds of memory

| Kind | In the castle | Example from the samples |
|---|---|---|
| Episodic: events | `wiki/episodic/` | The day the first loaf came out flat |
| Semantic: facts | `wiki/semantic/` | Hot water kills yeast |
| Escalation: hard-won fixes | `wiki/escalation/` | Dough did not rise: cause, fix, proof |
| Procedural: skills | `wiki/skills/` | How to proof yeast |

Keeping them apart means an agent opens only what its question needs.

## 🔁 Improve the loop, not the model

Nothing here retrains a model. What changes is what the next prompt contains:

1. You work with an agent.
2. The session is filed into the rooms.
3. The next agent reads the relevant page before it starts.
4. It makes fewer of the same mistakes, and you record what is new.

It is better to design a loop that prompts better agents than to write a better
prompt by hand every time.

## ⚗️ Distillation: pay for an answer once

When a small model is stuck, a stronger one can solve the problem. Write that
answer down with its cause, fix and proof, and a cheaper model can use it next
time. Mistakes become pages; proven pages become skills.

## 🙋 You are part of it

This is not a robot that records everything and decides for itself. It is an
agentic flow with a person in it. You choose what gets filed, you guide the
work, you answer the boardroom, and you delete or correct what is wrong.
