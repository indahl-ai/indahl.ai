# PKGINSTALL reproduce kit

Heuremen LLC · https://indahl.ai/pkginstall · https://indahl.ai/reproduce

This kit recomputes the PKGINSTALL headline number and its outcome label with the desk’s own code (its scoring lines, copied as written), from what the kit holds, with its network proxies pointed at a closed port.

## The command

```
python3 run.py --check
```

Needs Python 3.9 or later and nothing else. It prints one line of JSON and checks it against expected.json. The line it must print has sha256 `f3f8833cc26578670bf7804ca4a493e278c1c05f66d4a1513242d394043e31c5`.

## What it reproduces

The headline as the live feed https://indahl.ai/pkginstall/live.json served it at the feed stamp 01 Dec 07:51, read by us at 2026-12-01T08:48:59Z. The feed bytes had sha256 `2409d94774fba34badcb177e4a50ea57cb12939f15dec30fed6b0df10a7b36ad`.

- number: 531 of 531
- value: 0.0
- interval: 0.0 to 0.0072
- outcome: CONSISTENT

The live page can move inside the interval between releases. Each move outside it, or a change of label, gets a new row in the indahl.ai ledger, and a release is refused until this kit reproduces the number that row covers. The headline fields are the ones the ledger reads (`kit.json`, headline).

## Inputs

Not included. PyPI metadata is under the PyPI terms of service and not an open licence, so this kit carries no copy of the source data. MANIFEST.json lists each input file the desk’s scoring read, with its size, its sha256 and the time it was last written. Those exact files are kept and this kit is rerun on them before every release.

The input files are what the desk kept from its reads of the sources, with the time of each read where the desk records it. To check them, read the sources below again and compare. With a copy of the input files, `python3 run.py --check --inputs DIR` reruns the kit on them. A file whose sha256 differs from MANIFEST.json is named and the run stops. Sources change, so a later read can differ from ours.

- The top PyPI projects list of the date in data/listdate.txt, https://hugovk.github.io/top-pypi-packages/top-pypi-packages.json
- For each project, https://pypi.org/pypi/PROJECT/json, and pip install --dry-run of the command its description gives. Each row carries its read time.

## Sources and their terms

As the PKGINSTALL data pack lists them. Credit each source when using its values.

- PyPI JSON API, https://docs.pypi.org/api/json/. PyPI terms of service.
- Top PyPI Packages, https://hugovk.github.io/top-pypi-packages/. Public list.

## Input files

| File | Bytes | sha256 |
|---|---|---|
| data/projects.json | 158,560 | `6d3d76f600d020b3199960e91b68d873a75fb5619e1288c3b61e49649323ff9b` |
| data/listdate.txt | 19 | `39d56b0f60083c7fd3780c9f3bc893f085efb1f44cac663c60a6efe9cbfce361` |
| summary_pkginstall.json | 1,166 | `2409d94774fba34badcb177e4a50ea57cb12939f15dec30fed6b0df10a7b36ad` |

## Code

The desk’s tick script reads its sources, scores and publishes in one run, so it never runs in a kit. code/pkginstall_score.py is the scoring step of that script and nothing else: pkginstall_tick.py lines 112 to 116, the counts, the interval and the comparison block. The desk files it follows are under desk/, byte for byte, to read beside it. The scripts that run: code/pkginstall_score.py. Before every release the gate checks that this extract prints the number the desk published.

## Files

- kit.json: the steps, the output file and the headline fields.
- run.py: the command.
- expected.json and expected.sha256: the line run.py must print.
- published.json: the headline as the live feed served it when this kit was made.
- MANIFEST.json: every input and code file with its sha256.
- desk/: the desk scripts the extract follows, where the kit runs an extract.
- SHA256SUMS.txt: the sha256 of every file in this folder.

## Note

This kit recounts the class pip gave each command when the desk read it. pip resolves against the live PyPI index, which cannot be replayed, so those classes are inputs here.
