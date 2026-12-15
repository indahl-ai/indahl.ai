# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `83717a0af1ebf8de95e59d8da3ce094e8b3b5623e990fea0417d3cfd92e5154e`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 14 Dec 23:48, read by us at 2026-12-14T23:49:11Z. The feed bytes had sha256 `b07027b45dc96ad0f04123ba01370adad78617d4014887c498b6cf7c97b070c5`.

- number: 743 of 1,337
- value: 743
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
| data/portal_bls.json | 828 | `a47e49c0f5d9d33df11992103c7590e563e241aaeb3eb0e9fd7dc0cc82d7efd4` |
| data/portal_cdc.json | 129,529 | `839fe5cedeb93bf88349bcb6348c6fa1be4adf7e974f8d8262d9a8461182aa6f` |
| data/portal_cms.json | 2,303,926 | `df89ffa7f2fbfd562074a05db16152c43602fff168abe97da78b651a5b009125` |
| data/portal_energy.json | 98,897 | `aae1187fc4d4c279bea7425b47db50297fdd833a10510f9bf08a215d7cc28bc1` |
| data/portal_healthcare_gov.json | 39,052 | `384f5c1d9dc26f9917044db27c8cd93286f190a2c83c16c95b2b875d9bf02255` |
| data/portal_healthdata_gov.json | 2,999,567 | `8d5774bdb84a2b126e0000254ec6685154e6a1ef3a3654fb04a52ad34cbb7960` |
| data/portal_labor.json | 98,682 | `eef1da9b0ee6992f008a1636cfb248d3f5bbb388040762ea58b0586617f7b8ff` |
| data/portal_veterans_affairs.json | 59 | `ee72f863fa04d3c886a8e57ad3ac983a1854721c914f402f1dba2fc1b01b36a8` |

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
