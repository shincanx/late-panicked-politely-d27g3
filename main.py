"""Panicked Politely: an apology that files its panic under etiquette.

The line admits the message was seen, which removes the usual shelter
of pretending the notification never arrived. That honesty is the joke's
first turn: the sender was not unreachable, only overwhelmed.
Panicked politely compresses a whole social performance into two words.
The panic is real, but it has been dressed, seated, and taught manners.
Several business days borrows the language of shipping estimates and
corporate response windows, as if recovery required a processing queue.
Weekends apparently do not count toward emotional restoration.
One ordinary message becomes an incident requiring scheduled downtime,
not because it was hostile, but because replying demanded a self.
The apology therefore explains lateness without inventing an emergency.
No dead phone, no sudden travel, no conveniently vanished signal.
Instead it offers a tiny bureaucracy of feelings: received, panicked,
queued for recovery, and finally answered after internal approval.
That specificity makes the excuse feel oddly trustworthy.
It also flatters the recipient a little, since their message carried
enough weight to shut down operations for most of a working week.
The rhythm helps: a quick confession, a neat oxymoron, then the slow
administrative tail of business days stretching the delay out loud.
Sorry opens softly, so the absurdity lands as charm rather than defiance.
The speaker sounds self-aware enough to know the delay was excessive,
yet committed enough to the bit to report the recovery timetable.
It is the sound of someone returning from a very small, very formal crisis.
Nothing dramatic happened, and that is exactly why it took so long.
Revision note: tightened the reading so the corporate timetable, not
any invented emergency, carries the whole explanation for the delay.
Revision note: kept the confession first, because admitting it was seen
is what makes the polite panic funny instead of merely evasive.
"""

import os
from pathlib import Path

TEXT = "Sorry — I saw this, panicked politely, and needed several business days to recover."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
