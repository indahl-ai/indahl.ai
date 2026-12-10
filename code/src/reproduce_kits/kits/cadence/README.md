# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `4060fd9c2ea6600f8568f3109f052aa8ce81700b3b4bd9f7251f24f2903a6553`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 10 Dec 22:48, read by us at 2026-12-10T22:49:43Z. The feed bytes had sha256 `8e3c9c4b95db9e8eeed133cb2d3e3351ae56d27b8053c9cd3fd0e7a9eabdc8d6`.

- number: 567 of 996
- value: 567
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
| data/portal_bls.json | 827 | `200225bc31357b83fb065705ad10ca639abe4e8f23af60d07129e060410c2fb9` |
| data/portal_cdc.json | 129,119 | `d12389f922b0e7515c321a8b047ab9c2d259d8fdc5dc7ccdc347673bd0279d9d` |
| data/portal_cms.json | 2,300,698 | `16dfc2289a08f1075acccba3d5d648b136070a7a119bbd5131fd8b98f5e06cc6` |
| data/portal_energy.json | 98,897 | `a5dbfc49c5d5a7cd4713e31274a146ce24e28d0f5c66585fce9dbc52a02c3b2b` |
| data/portal_healthcare_gov.json | 39,052 | `5fb13969c11b9adc63c236cdfbb52da1dc338269132f88afe2e37a94a4c6adb2` |
| data/portal_healthdata_gov.json | 452,740 | `1eac0c98788ad3b4db2b9fdf1b9e9cc7d3a92525d712a41084fc7f1b81d5c413` |
| data/portal_labor.json | 98,682 | `9c8a6891119b01bcf9d08573792ddad86476063b60b8d6cc3196a50228d8f3e8` |
| data/portal_veterans_affairs.json | 59 | `e3dc518756e0c1bb8ca0d46ba1729289438b2400b91946a956dd2f7ce061a00f` |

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
