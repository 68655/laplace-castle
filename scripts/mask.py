"""Best-effort masking of secrets. It can miss things: do not rely on it alone."""
import re

PATTERNS = [
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.S), "[private key]"),
    (re.compile(r"\b(sk-[A-Za-z0-9_\-]{16,}|AIza[0-9A-Za-z_\-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|"
                r"github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|gsk_[A-Za-z0-9]{30,}|nvapi-[A-Za-z0-9_\-]{30,})"), "[key]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\b"), "[token]"),
    (re.compile(r"(?i)\b(password|passwd|secret|token|api[_ -]?key)(\s*[:=]\s*)(?!\[)\S+"), r"\1\2[hidden]"),
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{16,}"), "Bearer [token]"),
    (re.compile(r"[\w.+\-]+@[\w\-]+\.[\w.\-]+"), "[email]"),
]


def mask(text):
    for pattern, replacement in PATTERNS:
        text = pattern.sub(replacement, text)
    return text
