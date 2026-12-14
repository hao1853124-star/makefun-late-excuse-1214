#!/usr/bin/env python3
"""Parking-meter audit for the goose late excuse.

The joke needs three beats in order: the apology, the goose
seizing the spot, and the meter punchline that makes the goose
sound like a lawful tenant.  This validator keeps those beats
and writes the surviving line to /output/entry.txt.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 160
APOLOGY = "Sorry I'm late"
CULPRIT = "a goose took my parking spot"
GUARD = "guarded it"
PUNCHLINE = "like it had paid the meter"


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; the goose rejects paperwork")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; excuses end cleanly")
    return raw.decode("utf-8")


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line:
        problems.append("one line only; a paragraph is a confession")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    if not line.startswith(APOLOGY):
        problems.append("apology first, goose second")
    for beat in (CULPRIT, GUARD, PUNCHLINE):
        if beat not in line:
            problems.append(f"missing beat: {beat!r}")
    if line.index(CULPRIT) > line.index(PUNCHLINE):
        problems.append("the meter joke must land after the seizure")
    for cliche in ("traffic", "alarm", "dog ate", "train was"):
        if cliche in line.lower():
            problems.append(f"stock excuse banned: {cliche}")
    if line.count("goose") != 1:
        problems.append("exactly one goose; a flock is a different story")
    if not 14 <= len(line.split()) <= 24:
        problems.append("long enough to picture, short enough to blurt")
    if not line.endswith("."):
        problems.append("end with a full stop; the goose has spoken")
    if "parking spot, then" not in line:
        problems.append("seizure, comma, guard duty: keep the sequence")
    return problems


def main() -> int:
    line = read_entry()
    problems = audit(line)
    if problems:
        for problem in problems:
            print(f"objection: {problem}", file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    print(f"excuse accepted: {len(line)}/{CAP} chars, "
          f"{len(line.split())} words, meter paid by goose")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
