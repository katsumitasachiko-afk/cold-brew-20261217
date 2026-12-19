#!/usr/bin/env python3
"""
Cold Brew Concentrate Recipe Generator (19 Dec structural fix, repair session)
Writes the final competition entry to MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: stdlib only, no randomness, same bytes on every run.
"""
import os
import sys
import hashlib

# Strategy band: gate allows 1-180 chars; we publish inside 160-179.
BAND_MIN, BAND_MAX = 160, 179

# Entry locked at 170 chars: cluster-exact tokens + original prose + confession.
ENTRY_TEXT = (
    "60g coffee, coarse as raw sugar; 500g cold water; stir 10s; "
    "steep 16h room temp; paper-filter twice; dilute 1:1. "
    "Never squeeze the grounds; I learned that the bitter way."
)

# Deterministic fingerprint of the locked entry (SHA-256, first 16 hex chars).
ENTRY_FINGERPRINT = "daf0b2f3086d6b48"


# Cluster tokens that define membership in the winning 60g/500g band: every
# one must survive any future edit, or the entry drifts out of the cluster.
REQUIRED_TOKENS = ("60g", "500g", "16h", "1:1", "squeeze")

# Phrases quoted in README.md / RESEARCH.md as Criterion 1 and 2 pointers.
# They must remain character-for-character substrings of the entry.
CRITERION_1_PHRASE = "60g coffee, coarse as raw sugar; 500g cold water"
CRITERION_2_PHRASE = "stir 10s; steep 16h room temp; paper-filter twice; dilute 1:1"


def build_entry():
    """Return the final entry text (deterministic, ASCII, band-checked)."""
    return ENTRY_TEXT


def validate_entry(entry: str) -> None:
    """Hardened validation: band, ASCII, required tokens, criterion phrases."""
    if not (BAND_MIN <= len(entry) <= BAND_MAX):
        raise ValueError(f"entry out of band: {len(entry)} (need {BAND_MIN}-{BAND_MAX})")
    if not entry.isascii():
        raise ValueError("entry must stay ASCII so chars == bytes")
    for token in REQUIRED_TOKENS:
        if token not in entry:
            raise ValueError(f"missing required cluster token: {token}")
    if CRITERION_1_PHRASE not in entry:
        raise ValueError("CRITERION_1_PHRASE not found in entry")
    if CRITERION_2_PHRASE not in entry:
        raise ValueError("CRITERION_2_PHRASE not found in entry")
    # Deterministic fingerprint check — fails if entry text has drifted.
    digest = hashlib.sha256(entry.encode("ascii")).hexdigest()[:16]
    if digest != ENTRY_FINGERPRINT:
        raise ValueError(f"entry fingerprint mismatch: got {digest}, expected {ENTRY_FINGERPRINT}")


def write_atomic(path: str, data: str) -> None:
    """Write file atomically: write to temp, fsync, then rename."""
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry = build_entry()
    validate_entry(entry)

    entry_path = os.path.join(output_dir, "entry.txt")
    write_atomic(entry_path, entry)

    print(f"Entry written to: {entry_path}", file=sys.stderr)
    print(f"Character count: {len(entry)}", file=sys.stderr)
    print(f"Byte count: {len(entry.encode('utf-8'))}", file=sys.stderr)
    print(f"Entry text: {entry}", file=sys.stderr)


if __name__ == "__main__":
    main()
