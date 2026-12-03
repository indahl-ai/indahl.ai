# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `d2f18b547597cfe17b54726241828080dba6a9c0724b69486cff309e1ae34d05`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 03 Dec 22:48, read by us at 2026-12-03T22:49:32Z. The feed bytes had sha256 `9858037d38e3fedcc343b1d398d4ab935657abbb2e58b46596f1454e9c158a22`.

- number: 635 of 1,251
- value: 635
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
| data/portal_bls.json | 828 | `7b081ec209267d1c429d9259720907c50e92a4bce649bbf4ae06242d5eff9ab9` |
| data/portal_cdc.json | 129,119 | `56be6a2d82c3cf20c62bbe318157a3c168c1009e1bc94d148721185c1da2dc96` |
| data/portal_cms.json | 2,294,334 | `13b8066f22895781d444de5addc645c6ceed5dba645935970b31255aaffec936` |
| data/portal_energy.json | 98,897 | `05703d5dd66e2beed74a84aa9abbcfead9bc3ea24ce246341bd1ab20721616a2` |
| data/portal_healthcare_gov.json | 39,052 | `82869e74e2575eda4afb1b9fd078b38f15fed028d211456e60c3e4641cdc960c` |
| data/portal_healthdata_gov.json | 452,357 | `808feecd41568062f750718e9c12ff2b64d71b0dbd87d529511d8831cc4570d8` |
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
