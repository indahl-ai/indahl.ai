# CADENCE reproduce kit

Heuremen LLC · https://indahl.ai/cadence · https://indahl.ai/reproduce

This kit recomputes the CADENCE headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `3100cf3fe778bae8c4eca058207dd1e053a340177fbcdd8094a6bbf3d9e3a845`.

## What it reproduces

The headline as the live feed https://indahl.ai/cadence/live.json served it at the feed stamp 20 Dec 03:48, read by us at 2026-12-20T03:49:16Z. The feed bytes had sha256 `9d62f90aeeaad00df3e803f153f1aa5aaed8494713a9f3455b3a704e231707dc`.

- number: 740 of 1,339
- value: 740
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
| data/portal_bls.json | 828 | `16ded7f88b199b2071fd6adcb0736e569e2a78e9f97b2ede77d0ef46f5cc79e4` |
| data/portal_cdc.json | 130,182 | `519008dffca9864838dd4d919bdce713bcf1a212086d33285c962d43b7b3edb8` |
| data/portal_cms.json | 2,303,287 | `f80b74f7f6e12525be7174af209f36fa17e258b2818e1d789791d048137f7c3d` |
| data/portal_energy.json | 98,898 | `2236ec9ab33a143d166ee67e28b9a21f260d8f517eac70baf3c748775598a2cf` |
| data/portal_healthcare_gov.json | 39,052 | `1de2e4d867bc967b1bdf58a40cd5d412e78af4b80a5c5074fd31c1e76ddd7ea5` |
| data/portal_healthdata_gov.json | 2,999,567 | `8c87bf808096056981a5addd30b7757bc87a62a9acf1878ca779db1f3ef7854f` |
| data/portal_labor.json | 98,683 | `394427368c7745c7b361c8680e20355ae436db3b62d6c4129cf89cdcb28baf9f` |
| data/portal_veterans_affairs.json | 60 | `ca37b8ae869eded318a5cfc8ed0582c7326f5d5ee82cb72be1c194184134ba23` |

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
