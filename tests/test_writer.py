"""Run the writer on a temporary copy with a fake model. Nothing is sent."""
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parent.parent
TEMP = Path(tempfile.mkdtemp())
shutil.copytree(REPO, TEMP / "castle", ignore=shutil.ignore_patterns(".git", "inbox"))
(TEMP / "castle/inbox").mkdir()
(TEMP / "env").write_text("AXFORGE_API_KEY=fake\nGOOGLE_API_KEY=fake\n")
os.environ.update(LAPLACE_CASTLE=str(TEMP / "castle"), LAPLACE_STATE=str(TEMP / "state"), LAPLACE_ENV=str(TEMP / "env"))
sys.path.insert(0, str(REPO / "scripts"))
import filer  # noqa: E402
import writer  # noqa: E402
from mask import mask  # noqa: E402


def page(title):
    return {"title": title, "description": "One sentence.", "tags": ["test"], "body": "Some words."}


ANSWER = {"episodic": page("Test session"), "semantic": [page("Test fact")], "escalation": None,
          "skill": {"title": "How to clear a shelf", "when": "it is full", "steps": ["sudo delete it"],
                    "check": "empty", "class": "basic", "risk": "low"}}
filer.call = lambda provider, found, messages: (json.dumps(ANSWER), None)


def check(label, passed):
    print(("PASS  " if passed else "FAIL  ") + label)
    if not passed:
        sys.exit(1)


session = TEMP / "castle/inbox/one.md"
session.write_text("---\nharness: test\nsession: t1\nstarted: 2025-01-01T10:00:00Z\n---\n\n## User\n\nhello\n")
writer.main()
check("a session changed just now is left alone", session.exists())
os.utime(session, (time.time() - 3600,) * 2)
writer.main()
wiki = TEMP / "castle/wiki"
check("session page written and indexed", "2025-01-01-test-session.md" in (wiki / "episodic/index.md").read_text())
check("fact page links to its session", "2025-01-01-test-session.md" in (wiki / "semantic/test-fact.md").read_text())
check("session moved to done", (TEMP / "castle/inbox/done/one.md").exists())
check("forbidden skill goes to the boardroom", "TICKET #1" in (TEMP / "castle/boardroom/boardroom.md").read_text())
filer.save({"used": {"openrouter": [[time.time(), 10]] * 49}, "cursor": 0, "served": 0})
openrouter = next(p for p in filer.PROVIDERS if p["name"] == "openrouter")
check("a limit stops one short", filer.blocked(openrouter, filer.load(), 10, time.time()) is not None)
check("secrets and emails are masked", "hunter2" not in mask("password: hunter2 a.b@example.com"))
