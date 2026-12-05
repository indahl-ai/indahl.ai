# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `ccc0b442f74f6d695a1568e6452857779fdb5567342bfb16b9c11e21947e4f92`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 05 Dec 14:48, read by us at 2026-12-05T15:49:17Z. The feed bytes had sha256 `db5980fbb13a4ab203cc4c2a96af2f0fec640520ad93a90b36a7aef162a87f63`.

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
| data/portal_bls.json | 828 | `efb7a3bd95de6005d1b915707d3e8b0296841394b6b96913d433fcc28a51f831` |
| data/portal_cdc.json | 129,120 | `8115785a25e2c77f44ecbe78556631b92158e019b40b7184b615e24f37526daa` |
| data/portal_cms.json | 2,296,912 | `81c75396c06fd143eeebfa0bd331e7ac152e5a4040da8eac905b692186989c0c` |
| data/portal_energy.json | 98,897 | `e673a6fd191346b343ebcb6785c9b029be08cd2ffc6cbd1f4368599e7404665c` |
| data/portal_healthcare_gov.json | 39,052 | `0f714744187346c9e76a7cb92fbbd207d264591bd8e0ce8b1d7508762d63ed18` |
| data/portal_healthdata_gov.json | 452,741 | `e8a36ce4818979da2dddb7e26338f6687762216359469ea31cd5bcf87f83e48d` |
| data/portal_labor.json | 98,683 | `38ffb9dd2910d194369cd62f42fb824ef098342af5af9057f97f26d720bb9f10` |
| data/portal_veterans_affairs.json | 205,199 | `3272f22c20cf7af6b6475637b398f145eaeb2e294e47edc2e3b93b4caed4a6cb` |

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
