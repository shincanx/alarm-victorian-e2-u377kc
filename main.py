"""Victorian Child, Hand on Heart — a one-line alarm-clock bargain.

Craft notes for this second, deliberately different angle:

The joke is not the snooze itself but the wildly disproportionate
collateral offered for it. Half-asleep bargaining always works this
way: the present self, who wants nine more minutes, pays with the
future self's entire evening, and pays extravagantly because the
bill feels fictional at dawn. Here the payment is framed as a
solemn, almost ceremonial vow — bed at nine, like a Victorian
child, hand on heart — a picture of lamplight, stiff collars, and
discipline that nobody who is currently negotiating with a snooze
button has ever once honoured. The comedy lives in that gap
between the grandeur of the oath and the smallness of what it
buys, and in how recognisable the lie is: everyone has sworn a
magnificent early night to an alarm clock and then stayed up
exactly as late as usual. The closing gesture, hand on heart,
seals the promise with mock sincerity, as if a physical oath
could make a dawn bargain binding. Specificity does the rest:
nine o'clock is a real, checkable hour, the Victorian child is a
concrete costume for the future self, and the whole line stays
one breath long, the way something muttered into a pillow should.
No explanation follows it, because the alarm clock never gets one
either; it simply rings again nine minutes later, collecting on
a debt the speaker already knows will not be paid.
"""

import os
from pathlib import Path

LINE = "One more snooze and tonight I'll go to bed at nine like a Victorian child, hand on heart."


def validate(line: str) -> str:
    """Enforce the sealed gate locally: one line, 1-160 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
