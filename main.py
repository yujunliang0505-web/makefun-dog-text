"""The text your dog would send you.

Nine years of staring at the door (twenty minutes), and the
vacuum is forgivable, but only in exchange for chicken.
Written to /output/entry.txt, with a local fallback folder.
"""

from pathlib import Path

TEXT = (
    "hi. it's me. the good boy. i have been staring at the door "
    "for 9 years (20 minutes). bring chicken and i'll forgive "
    "the vacuum."
)
GATE = 160  # the bounty's stated cap, tighter than the 500 gate


def main():
    length = len(TEXT)
    if not 1 <= length <= GATE:
        raise SystemExit(f"text is {length} chars, gate is 1..{GATE}")
    # /output is where the gate reads; the local folder is a fallback.
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(TEXT + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {TEXT}")
        return
    raise SystemExit("no folder would accept the text")


if __name__ == "__main__":
    main()
