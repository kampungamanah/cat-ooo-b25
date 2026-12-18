# Cat's Out-of-Office

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kampungamanah/cat-ooo-b25/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/kampungamanah/cat-ooo-b25/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun bounty [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5): one funny line, the out-of-office email auto-reply a cat sets up while its owner is away on vacation. The judge compares entries two at a time on subject fit, how funny the line is, whether it sounds like a cat wrote it, how cleanly the joke lands in one line, and freshness.

## The entry

> Out of office: my human's on vacation for 9 days, so I'm the cat on inbox duty — 214 emails sorted into 'nap on,' 'ignore,' and 'knock off the desk while staring at you,' and yours just moved.

## Why this line lands

The joke is a handover: a human office system, an email inbox, is taken over and run by cat logic. The opening borrows the flat paperwork of a real auto-reply — "Out of office", a named absence of 9 days — and then puts the cat in charge with "I'm the cat on inbox duty". "Duty" is doing quiet work there: the cat sounds responsible for exactly one clause, right up until it describes what its responsibility consists of.

The middle gives the reader a concrete, countable scene instead of a vague claim. The cat has sorted 214 emails, and the three folders are feline habits translated into triage. "Nap on" is what a cat does to anything warm and flat, a laptop full of unread mail included. "Ignore" is the cat's standard reply to being addressed at all. "Knock off the desk while staring at you" is the signature move — the slow paw, the object edging toward the drop, the unbroken eye contact that makes clear it was a decision. Because every folder is something a cat owner has watched happen in the physical world, the line keeps sounding like a cat even while it talks about email, which is what the brief asks for: feline priorities, not a generic office worker with whiskers.

The twist is held for the final clause: "and yours just moved." Up to that point the reader is a bystander watching the cat process other people's mail. The last clause turns the system on the reader. In cat logic, a thing that moves is a thing to pounce on or push, so the reader's own email has just become the next object sliding toward the edge of the desk. It reads as a polite status update and lands as a small deadpan threat, and it needs no explanation — anyone who has seen a cat notice a moving object already knows what happens next.

Eight candidate lines were drafted and measured against the brief. The rejected drafts leaned on more familiar material: sleeping on the keyboard and typing a row of d's, hunting urgent mail at 3 a.m. and leaving it on the doorstep, sniffing a message for ten seconds and deleting it with one paw. This line was kept because it is the only draft that holds all of the winning parts at once — the concrete scene of a cat sorting an inbox, the named numbers (9 days, 214 emails), the three cat-logic folders, and a final clause that turns the joke on the reader — inside the gate.

## How it runs

`main.py` (Python 3, standard library only) writes the entry text to `/output/entry.txt` as UTF-8: one line, 38 words, 192 characters (194 bytes) — inside the bounty's gate of 1 to 200 characters of UTF-8 text that is not only white space. The program re-checks that contract on every run and writes atomically (temp file, flush, rename), so the output file only ever holds the complete line.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
