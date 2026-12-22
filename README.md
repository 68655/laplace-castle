<p align="center"><img src="assets/laplace-castle.png" alt="A pixel-art castle beside a stone bridge, titled Laplace Castle" width="100%"></p>

# Laplace Castle

**A second brain for AI agents, built from plain Markdown files.**

Agents forget everything when a chat ends. So you explain the same project
again, and they hit the same error again. Laplace Castle gives them one place to
remember what happened, what is true, how a problem was fixed and how to do a
job again.

The idea in one line: **the model does not learn; your loop improves.** Every
session leaves better notes, better notes make better prompts, and better
prompts make better agents. You stay in that loop and decide what matters.

```mermaid
flowchart LR
    A[You + your agent] -->|session| B[inbox]
    B --> C[Routing script]
    C --> D[Outside model]
    D --> E[Checks]
    E --> F[(wiki rooms)]
    F -->|read before working| A
    E -->|risky or unclear| G[Boardroom]
    G -->|your yes or no| F
```

## The castle and its rooms

A **room** is a folder with one job.

| Room | Question it answers |
|---|---|
| `inbox/` | What is waiting to be filed? |
| `wiki/episodic/` | What did we do, and when? |
| `wiki/semantic/` | What is true? |
| `wiki/escalation/` | I am stuck. Has this been solved? |
| `wiki/skills/` | How do I do this? |
| `boardroom/` | What needs your decision? |

You can add more rooms. See [how it works](docs/how-it-works.md#adding-a-room).

## Read next

| Guide | What you get |
|---|---|
| [Why Laplace Castle](docs/why.md) | The ideas behind it |
| [How it works](docs/how-it-works.md) | Rooms, routing, checks and you |
| [Build your own](docs/build-your-own.md) | Every step, from an empty folder |
| [Providers and keys](docs/providers.md) | Where to get free API keys |
| [Lessons learned](docs/lessons.md) | What broke, so it does not break for you |
| [Troubleshooting](docs/troubleshooting.md) | Common problems |
| [Roadmap](docs/roadmap.md) | What works today and what is coming |
| [Setup prompt](prompts/setup-prompt.md) | Let your agent set it up with you |

## Quick start

1. Make your own **private** copy. **Do not fork:** a fork of a public repo is
   public. Use **Use this template** and choose **Private**, or clone it and push
   to a new private repo. Your `wiki/` and `boardroom/` will hold personal data.
2. Copy `.env.example` to `~/.config/laplace-castle/.env`, run `chmod 600` on it
   and add at least one key.
3. Give your agent the [setup prompt](prompts/setup-prompt.md), or follow
   [Build your own](docs/build-your-own.md).

The pages in `wiki/` are **fictional samples** about learning to cook.

## Before you use it

**This is not a fully local second brain yet.** Filing is handed to outside
providers: your session is processed on their servers and the result comes back
to your files. Do not file anything you would not send to them. Keeping it local
is the goal of version 2. See the [roadmap](docs/roadmap.md).

Found a bug? See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under MIT.
