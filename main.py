"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The bounty wants one funny line: the auto-reply a cat sets up while
its owner is away on vacation. The gate accepts UTF-8 text of 1 to
200 characters that is not only white space, and the judge weighs
subject fit first, then whether the line is genuinely funny, then
whether it sounds like a cat rather than an office worker, then how
cleanly the joke lands, then freshness.

The line is built as an inbox handover done by cat logic. It opens
with the flat paperwork of a real auto-reply -- "Out of office", a
named absence of 9 days -- and immediately hands the job to the cat
("I'm the cat on inbox duty"). That phrase does two jobs at once:
it puts a cat in charge of a human system, and "duty" lets the cat
sound dutiful while it proceeds to do the opposite of office work.

The middle is the evidence, and it is deliberately countable: 214
emails already sorted. A vague claim that the cat is "handling
things" would be a stock joke; a specific pile of 214 sorted emails
is a scene a reader can picture, and the three folders are pure
feline triage. "Nap on" is what a cat does to anything warm and
flat, including, by extension, a laptop full of unread mail.
"Ignore" is the cat's default response to being addressed. "Knock
off the desk while staring at you" is the signature move: the slow
paw, the object sliding to the edge, and the unbroken eye contact
that says this was a decision, not an accident. Each folder is a
real cat habit translated into email management, so the line keeps
sounding like a cat even while it talks about an inbox.

The payoff is saved for the final clause: "and yours just moved."
Until then the reader has been watching the cat sort other people's
mail. That last clause turns the sorting system on the reader: in
cat logic, a thing that moves is a thing to pounce on or push, so
the reader's own email has just become the next object sliding
toward the edge of the desk. It is a small, deadpan threat delivered
as a status update, and it lands without explaining itself.

Eight candidate lines were drafted for this entry. The others leaned
on more familiar material -- sleeping on the keyboard and typing
"dddd", hunting urgent mail at 3 a.m., sniffing a message and
deleting it with one paw. This line was kept because it is the only
draft that holds the concrete scene (a cat sorting an inbox), the
named numbers (9 days, 214 emails), the cat-logic folders, and the
reader-facing final twist inside the 200-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Out of office: my human's on vacation for 9 days, so I'm the cat "
    "on inbox duty — 214 emails sorted into 'nap on,' 'ignore,' and "
    "'knock off the desk while staring at you,' and yours just moved."
)

OUTPUT = Path("/output/entry.txt")

# Gate contract from the kit: UTF-8 text of 1 to 200 characters, not
# only white space. The brief asks for one short line, so a line
# break is rejected here too. Checking on every run means a careless
# future edit to ENTRY fails loudly instead of at the gate.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return text if it satisfies the gate contract, else raise."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_atomically(path, text):
    """Write text to path via a sibling temp file and a rename.

    The grader runs this program twice and reads the file it leaves.
    Writing to a temporary name first, flushing it to disk, and then
    renaming over the target means /output/entry.txt only ever
    contains the complete line, never a partial write.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def main():
    write_atomically(OUTPUT, validate(ENTRY))


if __name__ == "__main__":
    main()
