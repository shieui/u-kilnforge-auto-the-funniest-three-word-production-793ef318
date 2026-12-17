#!/usr/bin/env python3
"""Print a three-word production outage alert with a parenthetical reason.

The program holds a small pool of candidate alerts, keeps the ones that
fit the form (exactly three words before a brief parenthetical, at most
140 characters), and writes the chosen line to /output/entry.txt.
"""

import os
import tempfile

# Candidate alerts drafted for this entry. Each is three words followed
# by a brief parenthetical reason rooted in production trouble.
CANDIDATES = [
    "Backup Was Screenshot (zoom in to restore)",
    "Canary Died Screaming (we promoted anyway)",
    "Logs Filled Disk (complaining about it)",
    "Auth Let Everyone (except paying users)",
    "Users Paged Us (monitoring took notes)",
    "Regex Ate CPU (validating one email)",
    "Database Locked Itself (keys inside transaction)",
    "Temporary Fix Aged (nine years, load-bearing)",
    "DNS Was Innocent (first time ever)",
    "Feature Flag Flipped (nobody flipped it)",
]

MAX_CHARS = 140


def is_valid(line):
    """Check the required form: three words, then a parenthetical."""
    if not line or len(line) > MAX_CHARS or line != line.strip():
        return False
    if "\n" in line or line.count("(") != 1 or line.count(")") != 1:
        return False
    if not line.endswith(")"):
        return False
    headline, _, reason = line.partition(" (")
    words = headline.split()
    if len(words) != 3 or not all(word.isalpha() for word in words):
        return False
    reason_words = reason[:-1].split()
    # The reason must stay brief: a twist, not an explanation.
    return 2 <= len(reason_words) <= 5


# Concrete production nouns make an alert feel real rather than generic.
PROD_NOUNS = {
    "backup", "canary", "logs", "auth", "pager", "regex", "database",
    "deploy", "rollback", "latency", "cache", "queue", "disk", "cpu",
}
# A vivid, slightly absurd image is what makes a line stick in a chat.
IMAGE_WORDS = {"screenshot": 6, "screaming": 4, "ghosted": 4, "haunted": 3}
# Parenthetical words that escalate the joke instead of explaining it.
ESCALATION_WORDS = {
    "zoom", "restore", "promoted", "complaining", "except", "nobody",
    "inside", "load-bearing",
}
# Well-worn outage memes earn a penalty: fresh angles beat cliches.
CLICHE_WORDS = {"dns", "friday", "kubernetes", "laptop"}


def score(line):
    """Rate a valid alert: specific, visual and brief beats merely short."""
    lowered = line.lower().strip("()")
    words = [word.strip("(),") for word in lowered.split()]
    points = 0.0
    points += 3 * sum(word in PROD_NOUNS for word in words)
    points += sum(IMAGE_WORDS.get(word, 0) for word in words)
    points += 2 * sum(word in ESCALATION_WORDS for word in words)
    points -= 4 * sum(word in CLICHE_WORDS for word in words)
    points -= len(line) / 10  # shorter is better when the laugh is equal
    return points


def choose(candidates):
    """Pick the valid candidate with the sharpest, most specific punchline."""
    valid = [line for line in candidates if is_valid(line)]
    if not valid:
        raise ValueError("no candidate fits the required form")
    return max(valid, key=lambda line: (score(line), -len(line)))


def write_entry(path, line):
    """Write the line atomically, readable by whoever grades it.

    The parent directory is created only when missing and is never
    chmodded: in the grader /output is a root-owned mount point. Only
    the file we create gets mode 0644 (mkstemp defaults to 0600, which
    a grader running as another user could not read).
    """
    parent = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, tmp_path = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    os.chmod(path, 0o644)


def main():
    line = choose(CANDIDATES)
    if not is_valid(line) or len(line) > MAX_CHARS:
        raise ValueError("chosen line does not fit the gate")
    # ENTRY_OUTPUT exists only so the program can be tested locally;
    # the graded run always writes /output/entry.txt.
    path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    write_entry(path, line)


if __name__ == "__main__":
    main()
