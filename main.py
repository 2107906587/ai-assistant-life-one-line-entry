"""One-line entry for "One Line, Real Laughs: Life With AI Assistants".

Construction notes
------------------
The joke is built around a single, concrete domestic moment rather than a
general complaint about technology. The narrator has done something entirely
reasonable on the surface: set a timed reminder before a date. The specific
time, 7:30, anchors the scene in an ordinary evening routine, and the content
of the reminder quietly confesses the narrator's real anxiety. That confession
is the engine of the humour. The narrator is not blaming the assistant for
being stupid or malfunctioning in some abstract way; the assistant is simply
being helpful in exactly the wrong social setting.

The structure follows a simple setup-and-reversal pattern. The first half
establishes a private instruction that was clearly meant for the narrator
alone. The second half moves that private instruction into public, on speaker,
at the worst possible moment. Keeping the scene to one reminder, one speaker,
and one date avoids stacking several unrelated gags on top of each other. The
final words carry the reversal, so the reader only learns where the
announcement happened at the very end of the sentence.

Several alternative directions were considered while drafting. A grocery
reminder that exposed the narrator's cooking habits had a clear scene, but the
stakes felt lower and the ending needed extra explanation. A workplace version
involving a boss was relatable, yet it leaned on a familiar office-comedy
setup. The first-date version was stronger because the reminder itself reveals
something the narrator was actively trying to hide, which makes the public
announcement funnier without needing an explanatory clause afterwards.

Revision history
----------------
First draft: the entry was written with a short reminder to "act normal" and
a speaker announcement during a first date. That version had the right shape,
but the reminder was vague and could have meant almost anything.

The wording was then made more specific so the private instruction itself
would be embarrassing if overheard. Naming the exact thing the narrator did
not want to mention gives the reader a clear picture in a few words and makes
the confession self-deprecating rather than a complaint about the assistant.

Further tightening is recorded in the later revisions of this file, where the
phrasing is checked for clarity, character count, and whether the punch still
lands in the final words without any trailing explanation.

First revision: "AI" was expanded to "AI assistant" so the subject matches the
bounty theme immediately, without relying on context. The verb phrase was also
changed from a vague announcement to the assistant reading the reminder aloud
on speaker. That small change makes the physical scene easier to picture: a
phone or smart speaker suddenly speaking in a quiet, socially delicate moment.
It also removes any doubt about what was announced, because the reader now
understands that the exact private reminder was spoken out loud.

Second revision: the ending was changed from the reminder being read "during"
the date to it being read "in front of" the date. That preposition matters.
"During" only places the announcement somewhere inside the evening, while
"in front of" puts the other person directly in the scene as a witness, which
is where the embarrassment actually comes from. The sentence still withholds
that witness until the final words, so the reader imagines a private reminder
first and only then realises who heard it. No extra reaction, apology, or
explanation was added after that point, because the joke is complete the
moment the audience for the reminder is revealed. The final wording was then
counted character by character to confirm it stays comfortably inside both
the bounty's 140-character limit and the preferred length range for the line.
"""

import os

ENTRY = (
    "I asked my AI assistant to remind me at 7:30 not to mention my ex, "
    "and it read it aloud on speaker in front of my first date."
)


def main() -> None:
    """Write the entry exactly to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as file:
        file.write(ENTRY)


if __name__ == "__main__":
    main()
