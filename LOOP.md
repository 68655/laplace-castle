# How a session becomes pages

1. A session is saved as one Markdown file in `inbox/`.
2. After 15 quiet minutes, `scripts/writer.py` takes it.
3. It sends `LLM.md`, the titles of related pages and the session to a model.
4. It checks the reply, writes pages, updates indexes and `wiki/log.md`.
5. The file moves to `inbox/done/`.

## Limits
- Each provider is stopped one request before its own limit; the next takes over.
- When none is available, sessions wait in `inbox/`.
- Three failed tries create one boardroom ticket.
- One run at a time.

## Boardroom
Put an `x` in YES or NO under a ticket. The next run acts on it.

## Never
Replaced pages are copied to the room's `archive/` folder, not deleted.
