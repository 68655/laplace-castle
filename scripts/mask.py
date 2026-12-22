"""Best-effort masking of secrets. It can miss things: do not rely on it alone."""
import re

NAME = r"[A-Za-z0-9_\-]*(?:password|passwd|secret|token|api[_ \-]?key|access[_\-]?key|private[_\-]?key)[A-Za-z0-9_\-]*"
PATTERNS = [
    # a key block that was cut off has no END line: hide to the end of the text
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----|\Z)", re.S), "[private key]"),
    (re.compile(r"\b(sk-[A-Za-z0-9_\-]{16,}|sk_(live|test)_[A-Za-z0-9]{10,}|hf_[A-Za-z0-9]{20,}|xox[abpr]-[A-Za-z0-9\-]{10,}|"
                r"AIza[0-9A-Za-z_\-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[0-9A-Z]{16}|"
                r"gsk_[A-Za-z0-9]{30,}|nvapi-[A-Za-z0-9_\-]{30,})"), "[key]"),
    (re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\b"), "[token]"),
    (re.compile(r"(?i)\b(authorization[\"']?\s*[:=]\s*[\"']?(?:basic|bearer|token)\s+)[A-Za-z0-9._~+/=\-]{8,}"), r"\1[hidden]"),
    (re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{16,}"), "Bearer [token]"),
    (re.compile(r"(\b[a-z][a-z0-9+.\-]*://)[^/\s:@]*:[^/\s@]+@", re.I), r"\1[hidden]@"),
    (re.compile(r"(?i)(" + NAME + r"[\"']?\s*[:=]\s*)(\"[^\"\n]*\"|'[^'\n]*'|(?!\[)[^\s,;\"']+)"), r"\1[hidden]"),
    (re.compile(r"[\w.+\-]+@[\w\-]+\.[\w.\-]+"), "[email]"),
]


def mask(text):
    for pattern, replacement in PATTERNS:
        text = pattern.sub(replacement, text)
    return text
