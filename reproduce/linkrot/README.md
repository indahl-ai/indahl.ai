# LETHE reproduce kit

Heuremen LLC · https://indahl.ai/linkrot · https://indahl.ai/reproduce

This kit recomputes the LETHE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `04a81f8304d4caac80aa21cdb1e3debc919ff71aaf7e31519dc1781196e97862`.

## What it reproduces

The headline as the live feed https://indahl.ai/linkrot/live.json served it at the feed stamp 14 Dec 09:35, read by us at 2026-12-14T09:49:16Z. The feed bytes had sha256 `e44496f922c4de2694faacb3efb8f728d39b6c31f0bb67ac722b0f8148a39763`.

- number: 3.6%
- value: 0.036
- interval: 0.0286 to 0.0451
- outcome: CANNOT_TELL

The live page can move inside the interval between releases. Each move outside it, or a change of label, gets a new row in the indahl.ai ledger, and a release is refused until this kit reproduces the number that row covers. The headline fields are the ones the ledger reads (`kit.json`, headline).

## Inputs

The exact files the desk’s scoring read, stored gzip-compressed under inputs/. run.py checks the sha256 of each one before it runs.

## Sources and their terms

As the LETHE data pack lists them. Credit each source when using its values.

- arXiv API abstracts and comments (links), https://info.arxiv.org/help/api/. CC0 1.0 for metadata.
- Link targets read over HTTP, https://indahl.ai/linkrot. Our own measurements.

## Input files

| File | Bytes | sha256 |
|---|---|---|
| data/links.json | 712,317 | `6d934d1d08c894753f14c398cd6aee587a5ef6887c512a485cd796778bd051e1` |
| summary_linkrot.json | 14,080 | `e44496f922c4de2694faacb3efb8f728d39b6c31f0bb67ac722b0f8148a39763` |

## Code

The desk’s tick script reads its sources, scores and publishes in one run, so it never runs in a kit. code/linkrot_score.py is the scoring step of that script and nothing else: linkrot_tick.py lines 84 to 92 and 101, the cell and combined functions and the all cell. The desk files it follows are under desk/, byte for byte, to read beside it. The scripts that run: code/linkrot_score.py. Before every release the gate checks that this extract prints the number the desk published.

## Files

- kit.json: the steps, the output file and the headline fields.
- run.py: the command.
- expected.json and expected.sha256: the line run.py must print.
- published.json: the headline as the live feed served it when this kit was made.
- MANIFEST.json: every input and code file with its sha256.
- desk/: the desk scripts the extract follows, where the kit runs an extract.
- SHA256SUMS.txt: the sha256 of every file in this folder.

## Note

The outcome needs the desk’s own live gate to have passed on the run (a planted live link and a planted dead link read as expected). That gate cannot be replayed, so the kit reads its result from summary_linkrot.json, the summary that run wrote.
