# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `ccc0b442f74f6d695a1568e6452857779fdb5567342bfb16b9c11e21947e4f92`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 01 Dec 19:48, read by us at 2026-12-01T20:48:54Z. The feed bytes had sha256 `4622e64c6ae92df07c27675a2473cdd4a0505c19ea434872e2bb7d0b0580e3be`.

- number: 631 of 1,251
- value: 631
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
| data/portal_bls.json | 828 | `831c8487e9dfcd98e5f57263574a793391997d053c57d30435b61c4336a099b5` |
| data/portal_cdc.json | 128,742 | `68d4a7a374c6403faa14112307115b380bc7c069b5462bb6e8b049ff6ea397ad` |
| data/portal_cms.json | 2,287,991 | `76a256fbfc4f29289ef8c8f86a9774de378f8988ac2f84cd706ffaa5bfcda83d` |
| data/portal_energy.json | 98,897 | `29321ba4396c6b3a46b123cb652dcc77decb93b9cd5b0b1692490fff1b502cfa` |
| data/portal_healthcare_gov.json | 39,052 | `2b1f266d920d01bcfbece837ce09a6d8b3ae2ae738edea50cd68904965f0b7eb` |
| data/portal_healthdata_gov.json | 452,358 | `f9468b859fece96843dd970fbb7de370ce69731c705a9083e3a63d2401088d72` |
| data/portal_labor.json | 98,683 | `305caa210a2475cded2f857f424d43fc620be7bfdd95d5148ad630475a3f25d4` |
| data/portal_veterans_affairs.json | 205,198 | `fb22c3385056ad28fed418b3c45ade4407737e26ee62f63404de8f29a807fb41` |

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
