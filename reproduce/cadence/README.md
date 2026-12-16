# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `167d82f819f0b4c3225d64a2f879940b75cb79b0073a462d50acace11e529f9f`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 16 Dec 19:48, read by us at 2026-12-16T19:49:40Z. The feed bytes had sha256 `1d1413bb795d6100979f8ec2ac48c8242ae93b67bcdc829ac8f1cb6f80d4b7ab`.

- number: 716 of 1,338
- value: 716
- outcome: none, this headline carries no outcome label

The live page can move inside the interval between releases. Each move outside it, or a change of label, gets a new row in the indahl.ai ledger, and a release is refused until this kit reproduces the number that row covers. The headline fields are the ones the ledger reads (`kit.json`, headline).

## Inputs

The exact files the desk’s scoring read, stored gzip-compressed under inputs/. run.py checks the sha256 of each one before it runs.

## Sources and their terms

As the CADENCE data pack lists them. Credit each source when using its values.

- Federal agency data.json catalogues (DCAT-US), https://resources.data.gov/resources/dcat-us/. U.S. government work, public domain (17 U.S.C. 105).

## Input files

| File | Bytes | sha256 |
|---|---|---|
| data/portal_bls.json | 828 | `19386aa3d3159334d8ee0f449ff7cd5170776a61ae9faa578c23763524061753` |
| data/portal_cdc.json | 129,529 | `660a88c81e05dfd9708ad4e518cc13a89ec5c3268b12f4e8d4e93ab063f88281` |
| data/portal_cms.json | 2,303,287 | `f1d7a64a1ce807cf0c04c8e8843b529e8cd45dd340511cb6ce83c6394b7fd015` |
| data/portal_energy.json | 98,897 | `c84f6aa3b8d564c1c75b11d41a4aa6bdecf10c3e49cdba60680589a5822d9b95` |
| data/portal_healthcare_gov.json | 39,053 | `5975c3197d4fd2e11531422679765bbba330ea4e48cf44417a49e202cdc782a3` |
| data/portal_healthdata_gov.json | 2,999,567 | `2c7886d25dddd7d6447ad6e74d65217860da87cef9cedbc5276629075603d795` |
| data/portal_labor.json | 98,683 | `de3260b9a42b394102098ed61f6c934e35759ded2cb668a4c27a2e4a5d21785b` |
| data/portal_veterans_affairs.json | 59 | `fd73249ad7cd025c4d7a9a319a32ae82723fa162d1a1c46e2c232494c8913fe6` |

## Code

The desk’s tick script reads its sources, scores and publishes in one run, so it never runs in a kit. code/cadence_score.py is the scoring step of that script and nothing else: cadence_tick.py lines 8 to 32 and 70 to 95, the interval and date readers and the series and overdue loop. The desk files it follows are under desk/, byte for byte, to read beside it. The scripts that run: code/cadence_score.py. Before every release the gate checks that this extract prints the number the desk published.

## Files

- kit.json: the steps, the output file and the headline fields.
- run.py: the command.
- expected.json and expected.sha256: the line run.py must print.
- published.json: the headline as the live feed served it when this kit was made.
- MANIFEST.json: every input and code file with its sha256.
- desk/: the desk scripts the extract follows, where the kit runs an extract.
- SHA256SUMS.txt: the sha256 of every file in this folder.
