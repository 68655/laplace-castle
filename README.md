![Laplace Castle](assets/laplace-castle.png)

# Laplace Castle

A shared memory for AI agents, kept as plain Markdown files. Your agents forget
everything between chats. The castle gives them one place to look things up:
what you did, what is true, how you fixed things and how to do them again.

No database and no server. You can read every page yourself.

## Folders

| Folder | What it holds |
|---|---|
| `inbox/` | Saved sessions waiting to be filed |
| `wiki/episodic/` | What happened: one page per session |
| `wiki/semantic/` | Lasting facts, each linked to its session |
| `wiki/escalation/` | Problems, causes, fixes and proof |
| `wiki/skills/` | Reviewed, reusable procedures |
| `boardroom/` | Decisions waiting for your yes or no |
| `templates/` | The shape of each kind of page |
| `scripts/` | The filing code |

The pages in `wiki/` are **fictional samples** about learning to cook. They show
how pages link together.

## How a session becomes a page

1. You save a session as a Markdown file in `inbox/`.
2. `scripts/writer.py` takes files that have been quiet for 15 minutes.
3. It sends `LLM.md` and the session to a model. If a provider is at its limit or
   fails, the next one takes over.
4. It checks the reply, writes the pages, updates the indexes and `wiki/log.md`,
   and moves the file to `inbox/done/`.

A proposed skill that is risky or unclear waits in `boardroom/boardroom.md`.

## Set up

You need Python 3.9 or later on macOS or Linux. There are no packages to install.

1. Make your own **private** copy of this repo.
2. Delete the sample pages, the sample lines in each index and `wiki/log.md`.
   Write `No pages yet.` in the empty indexes.
3. Copy `.env.example` to `~/.config/laplace-castle/.env`, run `chmod 600` on it
   and add at least one key. Cloudflare also needs an account ID.
4. Put a session file in `inbox/`:

   ```text
   ---
   harness: my-agent
   session: any-unique-name
   started: 2025-01-01T10:00:00Z
   ---

   ## User

   How do I stop rice sticking?

   ## Agent

   Rinse it first.
   ```

5. Run `python3 scripts/writer.py`. A file changed in the last 15 minutes is left
   for the next run.

Tell your agents where the folder is, and to follow `AGENTS.md`.

## Open it in Obsidian

Install [Obsidian](https://obsidian.md), choose **Open folder as vault**, pick
this folder and open **Graph view**.

## Privacy

- Your sessions are sent to the providers you add keys for. Some keep your text
  or train on it. Read their terms first.
- Masking of keys and emails is best-effort and can miss things.
- A copy you use for real holds your history. **Keep it private.**

## Coming next (not included yet)

- Hooks that save agent sessions to `inbox/` automatically
- A background job that runs the writer on a timer
- Asking a stronger model for help when an agent is stuck
- Cleaning up duplicate pages
- Cloud access and notifications

## Test

```bash
python3 tests/test_writer.py
```

## License

MIT
