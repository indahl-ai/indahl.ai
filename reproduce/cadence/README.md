# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `98841999cf2d0d2b3437196f761296f6ca23dff6209ea02155ac8aef090bce5c`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 03 Dec 15:48, read by us at 2026-12-03T15:49:40Z. The feed bytes had sha256 `b733f0292160c88dd9ef8e637181fb057ac741604e7904a0a62e073c21525026`.

- number: 633 of 1,251
- value: 633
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
| data/portal_bls.json | 828 | `8adfa271bf36a26980f84a6ef3c4e8253b6c6cec3033aa540f2fe2252e65800d` |
| data/portal_cdc.json | 129,119 | `56be6a2d82c3cf20c62bbe318157a3c168c1009e1bc94d148721185c1da2dc96` |
| data/portal_cms.json | 2,294,334 | `13b8066f22895781d444de5addc645c6ceed5dba645935970b31255aaffec936` |
| data/portal_energy.json | 98,897 | `05703d5dd66e2beed74a84aa9abbcfead9bc3ea24ce246341bd1ab20721616a2` |
| data/portal_healthcare_gov.json | 39,052 | `9415317fdee77f0c79c7f31be729477b3c2fa9fee63f01804bb0444e5dccd424` |
| data/portal_healthdata_gov.json | 452,358 | `599f845b87bfe2b5a5ff867843cc74e018f5bcf986bb70c80091f2a1a83a346d` |
| data/portal_labor.json | 98,682 | `d3b11fd2b82bf2ca715efc78d1b16ccabb0be4564c1f1c6d34aa2943ae0b92ab` |
| data/portal_veterans_affairs.json | 205,199 | `11102b38f50574fa6376812c0e3eea843067d4dbd64d07f2267e7ca502db9539` |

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
