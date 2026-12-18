"""The fridge at midnight, in one sentence.

Drafts that made the shortlist:
1. "Opening the fridge at midnight is just checking whether the
   leftovers have forgiven me yet." - sweet, but forgiveness is a
   soft punch; nothing snaps shut at the end.
2. "I stand in the fridge doorway like a bouncer deciding which
   leftovers are dressed well enough to come out." - a real picture,
   yet it needs the reader to build the club before laughing.
3. "I open the fridge at midnight hoping the cheese has become a
   different, more exciting cheese." - close. The repeated cheese is
   doing honest work, but the hope is vaguer than it should be.
4. "Midnight fridge visits are my stomach asking the light to
   confirm we are still poor in snacks." - cut: the sad fridge
   light is exactly the stock move this brief warns against.
5. The winner treats the fridge like a news feed being refreshed.
   Everyone has reopened that door two minutes after closing it,
   fully aware nothing changed, and "received new information"
   names the delusion precisely. The timestamp does the timing.

Revision pass: the two-minute gap is the joke's engine, so I
checked alternatives like "since dinner" and "since I last
checked" - both blur the absurdity. 11:58 implies a refresh
interval no fridge has ever honoured, and that false precision
is funnier than any vaguer phrasing. Line unchanged; validation
tightened below.
"""

import os
from pathlib import Path

LINE = (
    "At midnight I open the fridge like it might have received "
    "new information since 11:58."
)


def main() -> None:
    assert LINE.strip() == LINE, "no surrounding whitespace"
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert 1 <= len(LINE) <= 280, f"{len(LINE)} chars outside the gate"

    target = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
