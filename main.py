#!/usr/bin/env python3
"""Release Notes From Real Life — entry program for
u-mgwals-release-notes-from-real-life-d5b2f040.

Writes one brutally honest changelog line, 160 characters at most, for an
everyday habit: the Screen Time report that got better only because the
user kept opening Screen Time to check it.

The line is fixed: no randomness, no clock, no network, no input files.
It is checked twice — once against its pinned hash and byte count before
anything is written, and once by reading the written file back — so the
bytes on disk are exactly the bytes this program means to ship.
"""

import hashlib
import os
import sys

# The release note itself: 115 characters, one line. The metric that was
# supposed to cut screen time got better because the user checked the
# metric 38 times a day — the tool became the habit, and the funniest
# number lands last, flat and unflattering, like a real changelog.
ENTRY_TEXT = (
    "v7.0.1 \u2014 Screen Time (BUG-315): weekly average down 12%; user "
    "achieved this by checking Screen Time 38 times a day."
)

# Pinned identity of the exact bytes this program writes: the line plus
# one trailing newline, 118 bytes in total.
EXPECTED_BYTES = 118
EXPECTED_SHA256 = "86dcf9997a69363225fc0966871ffad7f990ff1de357457e6ff10834065215e1"


def prepare_output():
    """Return the exact bytes to write, after checking them in memory."""
    data = (ENTRY_TEXT + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")
    return data


def verify(path, data):
    """Read the written file back and confirm it is byte-identical."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit(f"read-back mismatch in {path}")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"read-back sha256 mismatch in {path}: {digest}")
    if len(written) != EXPECTED_BYTES:
        raise SystemExit(
            f"read-back byte count mismatch in {path}: {len(written)}"
        )
    text = written.decode("utf-8").rstrip("\n")
    if not 1 <= len(text) <= 160 or not text.strip():
        raise SystemExit(
            f"entry text fails the 1-160 character gate: {len(text)} chars"
        )
    return written


def main():
    data = prepare_output()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    verified = verify(path, data)
    print(f"wrote {path} ({len(verified)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
