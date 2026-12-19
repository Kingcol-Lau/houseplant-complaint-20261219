"""Houseplant's One-Line Complaint: writes the text to /output/entry.txt.

Candidates considered (one text message, a week unwatered):
 1. "Seven days, no water. I'm not dying, I'm just becoming the dried
    arrangement you apparently wanted."
 2. "You forgot me for a week, so I've told the cactus everything. He
    says hi. He also says you're next."
 3. "It's been a week. I've started photosynthesizing out of spite and
    honestly? I'm thriving on the drama. Water me."
 4. "Day 7 without water. I have updated my will: the cactus gets
    everything, you get the guilt."
 5. "A week without water and I've learned to love the dust. Don't
    bother coming back with a watering can and an apology."
The winner below keeps the will/cactus twist, adds the owner to the
inheritance as the final punch, and reads aloud in one breath.
"""
import os

LINE = (
    "Day seven without water: I've updated my will and left everything "
    "to the cactus, including you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
