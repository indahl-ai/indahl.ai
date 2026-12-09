# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `f247934a5fc20b451e95b91b7a17a435529d2b33b22dc67b476ec1c129468dc6`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 09 Dec 01:48, read by us at 2026-12-09T02:46:50Z. The feed bytes had sha256 `c169caa76a78535e011375410826eb3a998fe79cefbc00e40a2bcfaaf8cca2ed`.

- number: 636 of 1,251
- value: 636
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
| data/portal_bls.json | 828 | `d04029b71ed59e8bbdc4242dca22f11b591bf6efcb980200ad4dca0966a43388` |
| data/portal_cdc.json | 129,119 | `3dc7b09b7139ed3a355f2f684089ea91dbacd6dcfe1db1d075d06bbba3e7b15b` |
| data/portal_cms.json | 2,296,912 | `1853ccc10710fcda4745b0967856b83db4d8eced32af5e17bc0193ca5c7ca8ed` |
| data/portal_energy.json | 98,897 | `2f6bd87bb2b03979cc3a94ae7feb9c2e7de970466def142819511dc0f427fdc9` |
| data/portal_healthcare_gov.json | 39,052 | `a4bca83b87e582776a10b8c29eb34cba937d8162fd3ff782c8ee5fc41c0ed766` |
| data/portal_healthdata_gov.json | 452,741 | `cbbb128fd1f1773d21d484354567cc24228a223160cb4c65ff96db6c8e133bdc` |
| data/portal_labor.json | 98,683 | `cca6d42d5191afcb1d7e8f8feff15c624baebbd0f3d105f44cacd950baa02262` |
| data/portal_veterans_affairs.json | 205,198 | `be6d3e5ca771403aeb118cebcc089a2a074eb281e0af6167b3f385503bb4c3eb` |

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
