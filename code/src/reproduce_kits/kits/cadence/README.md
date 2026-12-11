# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `ad663835589792160c46b941ac49b74da19764a451f689f952cca805f4c64cb0`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 11 Dec 05:48, read by us at 2026-12-11T05:49:33Z. The feed bytes had sha256 `f66d60b78fcf9fe6d266a4c71e8117e1b2baa116ec391f881c03b6c552660356`.

- number: 748 of 1,335
- value: 748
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
| data/portal_bls.json | 829 | `e95ee0aeca3fb9aff5c48046e2f6b873493f14a0a180d1a824a9961a99e91a77` |
| data/portal_cdc.json | 129,119 | `d12389f922b0e7515c321a8b047ab9c2d259d8fdc5dc7ccdc347673bd0279d9d` |
| data/portal_cms.json | 2,300,698 | `16dfc2289a08f1075acccba3d5d648b136070a7a119bbd5131fd8b98f5e06cc6` |
| data/portal_energy.json | 98,897 | `a5dbfc49c5d5a7cd4713e31274a146ce24e28d0f5c66585fce9dbc52a02c3b2b` |
| data/portal_healthcare_gov.json | 39,052 | `1f07f0f7567d437277fbe07b099120519b75d7afb31d194f613bb64a64fa0327` |
| data/portal_healthdata_gov.json | 2,999,567 | `fed56b2e026622b445eddbb4a66653ef0d03ba3551a6f08ad8e6dc87d31e1fbb` |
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
