# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `2f4b97a4d8d012c25614c475e7f30e3a28460a9effab0f57a11ee23b19e52e8c`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 09 Dec 19:48, read by us at 2026-12-09T19:49:24Z. The feed bytes had sha256 `b5e866f6693a70da44d3112276f67eb5095cba66bc8411f4ac1a6a683c0279e3`.

- number: 637 of 1,252
- value: 637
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
| data/portal_bls.json | 828 | `0980f887c4216ac3c3e51927f7affd5e3afdf874c8be5b566109457b64ed9ea3` |
| data/portal_cdc.json | 129,119 | `d12309d4ecf428768234bc6dda962d71ec4a5c96e5cf203320a1a108c7372ed9` |
| data/portal_cms.json | 2,300,699 | `d02335e1ee19832c2484ec712377a08ee2ea2aeac3c6a5a6b437d3134da4fef0` |
| data/portal_energy.json | 98,897 | `2f6bd87bb2b03979cc3a94ae7feb9c2e7de970466def142819511dc0f427fdc9` |
| data/portal_healthcare_gov.json | 39,052 | `a4bca83b87e582776a10b8c29eb34cba937d8162fd3ff782c8ee5fc41c0ed766` |
| data/portal_healthdata_gov.json | 452,741 | `cbbb128fd1f1773d21d484354567cc24228a223160cb4c65ff96db6c8e133bdc` |
| data/portal_labor.json | 98,683 | `cca6d42d5191afcb1d7e8f8feff15c624baebbd0f3d105f44cacd950baa02262` |
| data/portal_veterans_affairs.json | 205,514 | `36a74d6f7fee6de757fbc8ffdca13ad461c63c4bf49b3bbd3b76d35599c7f13e` |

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
