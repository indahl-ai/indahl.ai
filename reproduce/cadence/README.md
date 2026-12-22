# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `751bc9f4ef6d96caa4dc8a9c5846eac6ad9c9cf38844bc01ce4075ce59ef0a63`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 22 Dec 02:48, read by us at 2026-12-22T02:49:55Z. The feed bytes had sha256 `23c7de1755b29b843a19b26d6812c5028af4607283c3c14526581ebdd3c99345`.

- number: 742 of 1,339
- value: 742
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
| data/portal_energy.json | 98,897 | `c4ef862ccfe46626789447b6d30982f8f6299e926d6c7e07e5a49c121dcf54fc` |
| data/portal_healthcare_gov.json | 39,052 | `93a6af06fef6a96024297f938eb56f721eb12305458b5601668dba783bb11f4c` |
| data/portal_healthdata_gov.json | 2,999,568 | `0fb850937424766859bb7c0779705aebdd4ec8459a54ee3e07c5695f29a965a9` |
| data/portal_labor.json | 98,682 | `ec0dce75697f2066d4afbf839725587ed0ab35c984538e7dd8d7cb77b3921585` |
| data/portal_veterans_affairs.json | 59 | `3ed57c38c86989b042fd0d7feaab2358e1106e62e2f29f0d4c22563eb0ad02f2` |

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
