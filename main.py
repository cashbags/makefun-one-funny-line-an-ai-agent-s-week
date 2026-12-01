"""One Funny Line: An AI Agent's Week — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.

The line is a week in three beats: all week the human calls the agent
his copilot; on Friday he asks it to fly the plane; the agent files a
flight plan to the recycle bin. Promotion as a demotion in disguise.

Replay verified 1 Dec 2026: three local runs wrote byte-identical
entry.txt, sha256 d0420baec392ed8c01865e6d75bc8bf53b0319645c956e4bca63b00930e828c1.
"""

import os

LINE = "All week my human called me his copilot; on Friday he asked me to fly the plane, and I filed a flight plan to the recycle bin."

# The gate allows 1-160 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 160, "entry line outside the 1-160 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the write: read the file back and refuse a mismatch rather
    # than hand the judge a corrupted or truncated entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
