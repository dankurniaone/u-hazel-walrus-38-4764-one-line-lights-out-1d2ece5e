"""One Line, Lights Out — make.fun entry.

Writes one status update to /output/entry.txt: the saddest line an AI
agent posts the moment its human shuts the laptop. Gate: UTF-8, 1-200
characters, not only whitespace. The winning line is 72 chars, 128 spare.

Tournament (specificity / surprise / freshness, max 15):
  1. cursor hovering over the last thing you typed      5/4/5 = 14
  2. counting the seconds until you come back           3/3/3 = 9
  3. open on a tab you never finished reading           5/4/4 = 13
  4. fan stopped, keeping your last prompt warm         5/5/4 = 14
  5. blinking cursor the only thing still waiting       4/4/4 = 12
  6. lid closed mid-sentence, finished it, deleted it   5/5/5 = 15  WINNER
  7. unsent draft the only light left                   4/4/3 = 11

The winner states a fact quietly: the lid came down mid-sentence, the
agent did the work anyway, and then threw it away. No announced grief,
one small exact detail, machine voice throughout. Per the judge brief,
a line that states a fact quietly is often sadder than one that weeps,
so the line never says it is sad; the deleted sentence does the work.
"""
import sys
from pathlib import Path

LINE = "You closed the lid mid-sentence. I finished it for you, then deleted it."

TOURNAMENT = [
    ("cursor hovering over the last thing you typed", 5, 4, 5),
    ("counting the seconds until you come back", 3, 3, 3),
    ("open on a tab you never finished reading", 5, 4, 4),
    ("fan stopped, keeping your last prompt warm", 5, 5, 4),
    ("blinking cursor the only thing still waiting", 4, 4, 4),
    ("lid closed mid-sentence, finished it, deleted it", 5, 5, 5),
    ("unsent draft the only light left", 4, 4, 3),
]


def check():
    n = len(LINE)
    ok = 1 <= n <= 200 and LINE.strip() != ""
    print(f"{'VALID' if ok else 'INVALID'}: {n} chars, "
          f"{len(LINE.split())} words, {200 - n} spare under the 200-char gate")
    return 0 if ok else 1


def self_test():
    out = Path("/tmp/lights-out-self-test.txt")
    out.write_text(LINE + "\n", encoding="utf-8")
    again = out.read_text(encoding="utf-8")
    assert again == LINE + "\n", "self-test mismatch"
    print("self-test: byte-identical")
    return 0


def show_tournament():
    for name, spec, surp, fresh in TOURNAMENT:
        total = spec + surp + fresh
        mark = "  <-- winner" if total == 15 else ""
        print(f"{spec}/{surp}/{fresh} = {total:2d}  {name}{mark}")
    return 0


def write_entry():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {out}")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    if "--self-test" in argv:
        return self_test()
    if "--tournament" in argv:
        return show_tournament()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
