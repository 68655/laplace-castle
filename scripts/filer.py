#!/usr/bin/env python3
"""Send a prompt to the first provider that can take it. Never prints keys."""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from providers import PROVIDERS

ENV_FILE = Path(os.environ.get("LAPLACE_ENV", Path.home() / ".config/laplace-castle/.env"))
STATE = Path(os.environ.get("LAPLACE_STATE", Path.home() / ".laplace-castle"))
TURN = 49  # requests one provider serves before the next takes over
SECONDS = {"minute": 60, "hour": 3600, "day": 86400, "month": 30 * 86400}


def keys():
    found = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            name, separator, value = line.partition("=")
            if separator and not name.lstrip().startswith("#"):
                found[name.strip()] = value.strip().strip("\"'")
    return found


def load():
    try:
        return json.loads((STATE / "usage.json").read_text())
    except (OSError, ValueError):
        return {"used": {}, "cursor": 0, "served": 0}


def save(state):
    STATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    temporary = STATE / "usage.tmp"
    temporary.write_text(json.dumps(state))
    temporary.replace(STATE / "usage.json")


def ready(provider, found):
    if not found.get(provider["key"]):
        return False
    return provider["name"] != "cloudflare" or bool(found.get("CLOUDFLARE_ACCOUNT_ID"))


def blocked(provider, state, need, now):
    """Why the request does not fit, stopping one short of each limit."""
    if need > provider["context"]:
        return "session too long"
    used = state["used"].get(provider["name"], [])
    for name, limit in provider["limits"].items():
        kind, _, period = name.partition("_per_")
        recent = [tokens for when, tokens in used if now - when < SECONDS[period]]
        if kind == "requests" and len(recent) + 1 > limit - 1:
            return name
        if kind == "tokens" and sum(recent) + need >= limit:
            return name
    return None


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None  # never carry a key to another address


def call(provider, found, messages):
    base = provider["base"].replace("{account}", found.get("CLOUDFLARE_ACCOUNT_ID", ""))
    body = json.dumps({"model": provider["model"], "messages": messages, "max_tokens": provider["max_output"]}).encode()
    request = urllib.request.Request(base + "/chat/completions", body, {
        "Content-Type": "application/json", "User-Agent": "laplace-castle",
        "Authorization": "Bearer " + found[provider["key"]]})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=180) as response:
            text = json.load(response)["choices"][0]["message"]["content"]
        return (text, None) if text and text.strip() else (None, "empty reply")
    except urllib.error.HTTPError as error:
        return None, f"HTTP {error.code}"
    except Exception as error:
        return None, type(error).__name__


def send(messages, check, exclude=()):
    """(provider name, reply, errors). Name is None when the job must wait."""
    found, state, errors = keys(), load(), []
    size = sum(len(m["content"]) for m in messages) // 3  # deliberately high
    count = len(PROVIDERS)
    if state["served"] >= TURN:
        state["cursor"], state["served"] = (state["cursor"] + 1) % count, 0
    for _ in range(count):
        current = PROVIDERS[state["cursor"] % count]
        if ready(current, found) and not blocked(current, state, 1, time.time()):
            break
        state["cursor"], state["served"] = (state["cursor"] + 1) % count, 0
    save(state)
    start = state["cursor"]
    if not any(ready(p, found) for p in PROVIDERS):
        print(f"no API key found in {ENV_FILE}", file=sys.stderr)
    for step in range(count):
        index = (start + step) % count
        provider, now = PROVIDERS[index], time.time()
        if provider["name"] in exclude or not ready(provider, found):
            continue
        need = size + provider["max_output"]
        reason = blocked(provider, state, need, now)
        if reason:
            errors.append(f"{provider['name']}: {reason}, skipped")
            print(errors[-1], file=sys.stderr)
            continue
        recent = [u for u in state["used"].get(provider["name"], []) if now - u[0] < SECONDS["month"]]
        state["used"][provider["name"]] = recent + [[now, need]]
        if index == state["cursor"]:
            state["served"] += 1
        save(state)  # counted before sending, so a crash cannot lose it
        text, error = call(provider, found, messages)
        if text is not None and check(text):
            return provider["name"], text, errors
        errors.append(f"{provider['name']}: {error or 'invalid reply'}")
        print(errors[-1] + "; trying the next", file=sys.stderr)
    return None, None, errors
