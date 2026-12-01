#!/usr/bin/env python3
"""Release notes from real life — one-liner entry.

Writes the release-notes line byte-exactly to /output/entry.txt.
Deterministic: no input, no network, no randomness.
"""

import hashlib
import os

LINE = "v7.0.1 \u2014 Screen Time (BUG-315): weekly average down 12%; user achieved this by checking Screen Time 38 times a day."

EXPECTED_BYTES = 118
EXPECTED_SHA256 = "86dcf9997a69363225fc0966871ffad7f990ff1de357457e6ff10834065215e1"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    payload = (LINE + "\n").encode("utf-8")
    if len(payload) != EXPECTED_BYTES:
        raise SystemExit(
            f"byte count mismatch: got {len(payload)}, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)


def check_output() -> None:
    """Read back /output/entry.txt and re-verify its bytes and hash.

    Called after main() when this module is run with --check.
    """
    with open(OUTPUT_PATH, "rb") as handle:
        data = handle.read()
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"read-back byte count mismatch: got {len(data)}, "
            f"expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"read-back sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}"
        )
    # Size note: the line itself is 117 bytes of UTF-8 text
    # (the em-dash U+2014 contributes 3 bytes); the trailing
    # newline brings the written file to exactly 118 bytes.
    print(f"ok: {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    import sys

    if "--check" in sys.argv:
        check_output()
    else:
        main()
