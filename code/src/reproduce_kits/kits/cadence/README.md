# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `56f17ef1786d995a1ffcce89ee18911f52a392e6bd150a587140445edc9d094e`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 01 Dec 10:48, read by us at 2026-12-01T11:49:16Z. The feed bytes had sha256 `fa9691661cab9924c2cb5ee3d22e3afaf79538c02420cf5a85056e7883bf6a55`.

- number: 640 of 1,247
- value: 640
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
| data/portal_bls.json | 828 | `56d1f2bc1e10294effc054bea18b312523f023793d61866784dde6bdf4035c5b` |
| data/portal_cdc.json | 128,742 | `68d4a7a374c6403faa14112307115b380bc7c069b5462bb6e8b049ff6ea397ad` |
| data/portal_cms.json | 2,287,991 | `76a256fbfc4f29289ef8c8f86a9774de378f8988ac2f84cd706ffaa5bfcda83d` |
| data/portal_energy.json | 98,897 | `acf40e96dbdd75b3a965ce93f4f3271c70253aacd8f7e211cc3af6e7b955bade` |
| data/portal_healthcare_gov.json | 39,052 | `a17904bce0f35eb178e8cd040829ba67dc199d3a1f0ad5b0bf01998ccaae1e35` |
| data/portal_healthdata_gov.json | 449,464 | `9b877bf68898ac6ed37b06ee148efda69bb0337fdeb768e35473964b13121518` |
| data/portal_labor.json | 98,683 | `e7b34454146ca0a55955427c90a13421ca3fc18024fdfacd2aa59668e5da303d` |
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
