# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `b2d8ee8125f01532ba8e692d3596c301287bbed7b97d314036dfd65bfede3847`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 17 Dec 02:48, read by us at 2026-12-17T02:49:26Z. The feed bytes had sha256 `d5e8038e0d4f325d11d48357f800faf05e3ee03842bb1222e88122b02270e067`.

- number: 726 of 1,339
- value: 726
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
| data/portal_bls.json | 828 | `19386aa3d3159334d8ee0f449ff7cd5170776a61ae9faa578c23763524061753` |
| data/portal_cdc.json | 130,182 | `bddb9ff6e47124bb83ff270884fa22aff01448f62ad8992ae3b0c84460ba6a9c` |
| data/portal_cms.json | 2,303,287 | `f1d7a64a1ce807cf0c04c8e8843b529e8cd45dd340511cb6ce83c6394b7fd015` |
| data/portal_energy.json | 98,897 | `4b89aed1eb59a04e1e2447a845cea2931d4b9f27ecc6103a2a5ca2ac8bd0f002` |
| data/portal_healthcare_gov.json | 39,053 | `5975c3197d4fd2e11531422679765bbba330ea4e48cf44417a49e202cdc782a3` |
| data/portal_healthdata_gov.json | 2,999,567 | `2c7886d25dddd7d6447ad6e74d65217860da87cef9cedbc5276629075603d795` |
| data/portal_labor.json | 98,682 | `31f7b8eda471e2f230451d4b8d00fde5dfc35d42f3a65b8a037063d5527e28ca` |
| data/portal_veterans_affairs.json | 59 | `4cfca0270d0c4edec2622b0e5a23be34c06c9fea3b41c815568f513041113a3c` |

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
