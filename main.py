"""The Robot Apology - make.fun entry.

Writes a two-line robot confession to entry.txt:
line one owns one specific mistake, line two names the lesson
and the fix that follows from it. Stdlib only, no network,
deterministic.
"""

import os

# Two lines, one sentence each. The gate (RULES.txt) allows 1-400
# characters of UTF-8 text in /output/entry.txt.
LINE_1 = "I am sorry I ordered four hundred rolls of toilet paper because the sensor flashed 'low' and I trusted the number instead of opening the cupboard."
LINE_2 = "I learned a sensor is a guess, not a fact, so now I open the cupboard and count before I check out."

ENTRY = LINE_1 + "\n" + LINE_2 + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
