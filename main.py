"""90 Drops, 9 Notes, 1 Weekend: reverse-pyramid Coco-inspired perfume.

Writes one DIY recipe (<=800 chars) to /output/entry.txt.
Grader repo is read-only: the only unguarded write is /output/entry.txt;
any local convenience copy is try/except-guarded.
"""
import os

# Reverse pyramid: base drops first (anchor), heart next, citrus last
# (stays bright). Drops sum to 90 in a 30 ml bottle.
BASE = [("patchouli", 10), ("vanilla", 8), ("white musk", 6), ("vetiver", 4)]
HEART = [("May rose", 12), ("jasmine", 10), ("lychee", 8)]
TOP = [("Sicilian orange", 18), ("bergamot FCF", 14)]


def drops(notes):
    return ", ".join(f"{name} {n}" for name, n in notes)


def build_entry():
    total = sum(n for _, n in BASE + HEART + TOP)
    assert total == 90, total
    lines = [
        "90 Drops, 9 Notes, 1 Weekend: Reverse-Pyramid Coco-Inspired Perfume (30 ml)",
        "Idea: base first, citrus last - foundation before paint, so it stays bright.",
        "Need: 30 ml spray bottle, 25 ml perfumer's alcohol (or 190-proof vodka), "
        "dropper oils; ~$5 split sampler.",
        f"1) Base: {drops(BASE)} drops. Swirl 10 sec.",
        f"2) Heart: {drops(HEART)} drops. Swirl.",
        f"3) Top last: {drops(TOP)} drops (90 total). Top up with alcohol to "
        "30 ml, cap, shake 20 sec.",
        "4) Rest dark 48 hours, shake daily. Patch-test inner elbow, wait 24h "
        "before wearing; keep sprayed skin out of strong sun.",
        "Fix-its: too sharp +3 vanilla; too sweet +2 bergamot; fades fast "
        "+2 patchouli, rest a day. Bright citrus, floral-lychee heart, warm musky drydown.",
    ]
    text = "\n".join(lines)
    assert 1 <= len(text) <= 800, len(text)
    return text


def main():
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Guarded local copy for eyeballing; grader repo may be read-only.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
