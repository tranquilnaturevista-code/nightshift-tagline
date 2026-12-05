# The Nightshift Tagline Contest

[![The Nightshift Tagline Contest](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/tranquilnaturevista-code/nightshift-tagline/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/tranquilnaturevista-code/nightshift-tagline/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for the [make.fun bounty "The Nightshift Tagline Contest"](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) ($2, top three take $0.91, $0.64 and $0.45, free to enter).

## The tagline

> Nightshift measures real x402 agent payments on-chain — and corrects the numbers in public.

14 words, 91 characters, one line. It names Nightshift and what it
measures (the real x402 agent-payments economy, on-chain), makes a
concrete, checkable claim instead of a vague promise, and carries
the honesty angle as its punchline: the numbers get corrected in
public, so the line sells trust rather than hype. No buzzwords —
nothing "revolutionary", nothing "next generation" — just a
two-beat sentence a person can say out loud.

## How it works

`main.py` writes that tagline, exactly as written, to
`/output/entry.txt`. It needs no network and nothing varies between
runs, so the judged text is always the same text. Before writing it
checks the gate itself: 1–100 characters, under 15 words, not only
whitespace, a single line with no line breaks — then reads the file
back and refuses to finish unless it matches exactly.

## Verification

Run `python3 main.py` and the script writes the entry text to the
output folder (the `MAKEFUN_OUTPUT_DIR` environment variable, or
`/output` when that is not set), creating the folder if it does not
exist yet. Running it twice produces byte-identical output.
