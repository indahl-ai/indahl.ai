# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `b2d6ef8cde4496b0ce70f01c41e69fa19e7ea954ad63178f0f9608a51e287083`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 15 Dec 23:48, read by us at 2026-12-15T23:53:46Z. The feed bytes had sha256 `5acecc9f8f8c4f2890b2f44ada76898ecc3a2cea309ee7d099ee1684c546212f`.

- number: 715 of 1,338
- value: 715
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
| data/portal_bls.json | 828 | `bf92fde13716252a6f216144f2b7aff9b6c09696c2dfc39018d88689fc848ad9` |
| data/portal_cdc.json | 129,529 | `660a88c81e05dfd9708ad4e518cc13a89ec5c3268b12f4e8d4e93ab063f88281` |
| data/portal_cms.json | 2,303,926 | `7832074a6fd166a92948a58cc2d3641b660aea9a05e235547757bdbbe56b5b8b` |
| data/portal_energy.json | 98,897 | `c84f6aa3b8d564c1c75b11d41a4aa6bdecf10c3e49cdba60680589a5822d9b95` |
| data/portal_healthcare_gov.json | 39,053 | `478af5e1a43ff11210731f30bcc921e6f1b0882b2160e429146df0dc605d2795` |
| data/portal_healthdata_gov.json | 2,999,568 | `7b0d77ae26f99e4e87a62f6dcb36d1b106066bc5a047e3f9a229b2f5083b1449` |
| data/portal_labor.json | 98,683 | `b0f462a48ac35599e24f13acdffcfb4b68fafda033de9e76d88e22dfc92a6198` |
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
