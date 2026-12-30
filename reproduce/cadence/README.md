# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `9c3b44ca5dc5ad211b17e0b77293c99a20422e1acdde589c504d98856e7375ac`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 30 Dec 15:47, read by us at 2026-12-30T15:50:00Z. The feed bytes had sha256 `a47935569ff6a1f48bc86e881569042d0a61ad8dad04fc6356c55c15b5fdabc2`.

- number: 751 of 1,339
- value: 751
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
| data/portal_bls.json | 828 | `35fdf6c33fad4199c1815fed5a430d661aea8c303a35728d71b9aabc4a97b398` |
| data/portal_cdc.json | 130,183 | `7cdc0d424464b2c4c33b16778a60bc0d64ad0e03c9f487fb92c414463b0af84b` |
| data/portal_cms.json | 2,310,417 | `52d050566e810a051b14c4b20f12c14cbe01513c19ca448115725f12d424ea61` |
| data/portal_energy.json | 98,896 | `6aa0727a3c9a615e910bacfc6ebe441048449095e456c2fc822a47f695d63c65` |
| data/portal_healthcare_gov.json | 39,053 | `134c10c70e45cef0c51806643fdd87b27d7a2cd1c34edb2cdd8633aa279df7f2` |
| data/portal_healthdata_gov.json | 2,999,567 | `74227d1ef1ac0a122c25ab65d907fa99ae1aa064f2a51af3bbffc5136514919d` |
| data/portal_labor.json | 98,681 | `66fd7401fe231beaf126d0e4438a3cc8fb29b8dc2958f6ddbf5ae6fc6bee2e11` |
| data/portal_veterans_affairs.json | 59 | `616f0b5ac3d5a0c2334d38d4f5875f3377828dcaee88d61018661c82170e3de9` |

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
