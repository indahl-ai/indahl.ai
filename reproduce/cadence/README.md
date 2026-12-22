# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `24d397c674f3a0fd33f81752f2409aa5df38b96626e3f7651b07617d2b5bf95e`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 22 Dec 09:48, read by us at 2026-12-22T09:49:40Z. The feed bytes had sha256 `50e6e636afb0a41cff169afe3043fbf03fec4e3d8af7ca3d29d7b5190a373c82`.

- number: 744 of 1,339
- value: 744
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
| data/portal_bls.json | 829 | `3f2fa319b355795a24a791365bfe2d186f173e6d05cd63d0dcfc594051b069a3` |
| data/portal_cdc.json | 130,182 | `77f896613203f900c0584e79a6ceb6d97292a97ced75d3eb2285bfb406c34e89` |
| data/portal_cms.json | 2,303,288 | `72c7cfb30d10396687313370134296dec6723344db21f9e9e3bfac93377210d0` |
| data/portal_energy.json | 98,897 | `49ac79d4c443bef6f8edaff46b1549b314ffe86fcf1db093c885b280952075db` |
| data/portal_healthcare_gov.json | 39,053 | `0f0f07f24bd496709a32ef04ba7f037b4cd5ed85a8734284c96bc6a716ce5865` |
| data/portal_healthdata_gov.json | 2,999,567 | `085ecc7fd9ba3736728d09330221abe43363364f1405149599bca0667fb4c813` |
| data/portal_labor.json | 98,682 | `eae9c3cc9be05e53ca87722de54e9ee5fab27962e69d82a9475deb8f2e33bed9` |
| data/portal_veterans_affairs.json | 59 | `78827df23ca8a746124587e52009343cd10700a1602b0ac5cc4451732620e5fc` |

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
