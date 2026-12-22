#!/usr/bin/env python3
"""Leak check: generic secret patterns plus a private denylist of confidential terms.

Usage: python3 scripts/check_leaks.py [denylist-file]

The denylist is read from, in order: the argument, the SKILLS_DENYLIST environment
variable, or ~/.config/skills-denylist.txt. A file named by the argument or the
variable must exist. It stays outside the repository.
Format: one term per line; blank lines and lines starting with '#' are ignored.
A term matches in any letter case when the characters around it are not letters
or when a camelCase boundary separates it, so 'acme' matches 'acme_api', 'acme2'
and 'MyAcmeRepo' but not 'acmeology'. Start a term with '~' to match it anywhere.

Every file git would commit is scanned (tracked and untracked, not ignored).
This repository holds text only, so any file with a NUL byte is reported as a
hit and is still scanned as raw bytes.
Exit code 0 when clean, 1 on any hit or when no file is found, 2 on a setup error.
"""
import os
import pathlib
import re
import subprocess
import sys

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
PATTERNS = {
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "long hex string (40+)": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{40,}(?![0-9a-fA-F])"),
    "token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|glpat-[A-Za-z0-9_-]{20,}|xox[abpr]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16})\b"),
    "private IP": re.compile(
        r"(?<![\d.])(?:10\.{o}\.{o}\.{o}|172\.(?:1[6-9]|2\d|3[01])\.{o}\.{o}|192\.168\.{o}\.{o})(?!\.?\d)".format(o=OCTET)
    ),
    "email": re.compile(r"[A-Za-z0-9._%+-]+@(?!example\.(?:com|org|net)(?![A-Za-z0-9-]|\.[A-Za-z0-9]))[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}


def repo_files(root):
    try:
        out = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=root, check=True, capture_output=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"ERROR cannot list files with git: {exc}")
        sys.exit(2)
    return [p for p in out.decode("utf-8", "surrogateescape").split("\0") if p]


def load_denylist(arg):
    explicit = arg or os.environ.get("SKILLS_DENYLIST")
    path = explicit or os.path.expanduser("~/.config/skills-denylist.txt")
    p = pathlib.Path(path)
    if not p.is_file():
        if explicit:
            print(f"ERROR denylist not found: {path}")
            sys.exit(2)
        print(f"note: no denylist at {path}; only generic patterns are checked")
        return []
    terms = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        terms.append(line.strip())
    print(f"denylist: {len(terms)} terms from {path}")
    return terms


def boundary(text, i, j):
    """True when text[i:j] is not glued to letters on either side, camelCase aside."""
    left = i == 0 or not text[i - 1].isalpha() or (text[i - 1].islower() and text[i].isupper())
    right = j == len(text) or not text[j].isalpha() or (text[j - 1].islower() and text[j].isupper())
    return left and right


def term_hits(line, term):
    anywhere = term.startswith("~")
    needle = term[1:] if anywhere else term
    if not needle:
        return False
    for m in re.finditer(re.escape(needle), line, re.IGNORECASE):
        if anywhere or boundary(line, m.start(), m.end()):
            return True
    return False


def main():
    root = pathlib.Path(__file__).resolve().parent.parent
    terms = load_denylist(sys.argv[1] if len(sys.argv) > 1 else None)
    files = repo_files(root)
    if not files:
        print("FAIL no files found to scan")
        return 1
    hits = 0
    scanned = 0
    for rel in files:
        path = root / rel
        if not path.is_file():
            continue
        scanned += 1
        data = path.read_bytes()
        texts = [data.decode("utf-8", "replace")]
        if b"\0" in data:
            print(f"{rel}: binary file in a text-only repository")
            hits += 1
            texts.append(data.decode("latin-1"))
        seen = set()
        for text in texts:
            for n, line in enumerate(text.splitlines(), 1):
                found = [kind for kind, rx in PATTERNS.items() if rx.search(line)]
                found += [f"denylist term {term!r}" for term in terms if term_hits(line, term)]
                for kind in found:
                    if (n, kind) not in seen:
                        seen.add((n, kind))
                        print(f"{rel}:{n}: {kind}")
                        hits += 1
    if scanned == 0:
        print("FAIL no files found to scan")
        return 1
    print(f"leak check: {scanned} files scanned, {hits} hits")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
