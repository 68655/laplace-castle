# ⚙️ How it works

## 📥 From session to pages

1. A session is saved as a Markdown file in `inbox/`.
2. `scripts/writer.py` waits until the file has been quiet for 15 minutes.
3. Common kinds of keys, passwords and email addresses are masked. Masking
   misses things, so never paste a secret into a chat.
4. It sends [`LLM.md`](../LLM.md), related page titles and the session to a model.
5. The reply must be JSON in the exact shape `LLM.md` asks for.
6. The script, not the model, writes the pages, indexes and log.
7. The session moves to `inbox/done/`.

The model only returns text. It has no access to your files.

## 🔀 Routing between providers

`scripts/filer.py` and `scripts/providers.py` form the router.

- Providers are tried in a fixed order.
- One provider takes up to 49 requests, then the next takes over.
- Each is stopped one short of its own limit.
- A session too long for one provider goes to the next that can hold it.
- An error or an unusable reply passes that job to the next provider.
- When none can take it, the session waits in `inbox/`.

A session that keeps failing may be sent to every provider you added.

This is why several free tiers can work together as one steady service.

## 📐 Open Knowledge Format

Pages follow the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format)
(OKF) v0.3: Markdown with a small block of YAML at the top. Google Cloud
introduced it, and it now has its own GitHub organisation.

- A **bundle** is a folder tree of these files, here `wiki/`.
- `index.md` lists what is in a folder, so an agent reads the list first.
- `log.md` records changes by date.
- `type` says what kind of page it is.
- `sources`, `generated` and `status` say where a claim came from and whether to
  trust it.

Page shapes are in [`templates/`](../templates/).

## 🛠️ Skills: how the castle improves

A session that proves a repeatable procedure can propose a skill. It must pass
[`SKILLS.md`](../SKILLS.md): a scan for forbidden actions, then review by a
second model. Low and medium risk skills that pass are saved. Everything else
waits for you.

A skill is a written procedure that agents read. It does not run by itself.

## 🔍 What the screening can and cannot do

The script looks for risky words and commands. A skill that has them, or that
would replace another, waits for you. A fact, fix or session page with a risky
command is saved as `draft` with a warning. It is a word list, not a sandbox: it
can be got around. Read a command before you let an agent run it.

## 🆘 Escalation: not solving it twice

A problem is filed with its error, attempts, cause, fix and proof. Without proof
it stays marked `draft`. An agent that is stuck looks here first, then in skills.

## ⚖️ The boardroom: you decide

Open `boardroom/boardroom.md`, read the ticket, put an `x` in YES or NO and save.
The next run acts on it.

## 🗄️ Nothing is deleted

When a page is replaced, the old version is copied to the room's `archive/`
folder and marked deprecated.

## ➕ Adding a room

A room is a folder, so you can add one, for example `wiki/decisions/`.

1. Create the folder with an `index.md`, and link it from `wiki/index.md`.
2. Describe the new key in `LLM.md`.
3. Teach `apply()` in `scripts/writer.py` to save that key, and add the room to
   `related()` if the model should see its titles.
4. Add a template, then run the test.

Steps 2 and 3 are needed because the script only files into the rooms it knows.
