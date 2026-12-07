#!/usr/bin/env bash
# preflight_fast.sh (7 Dec 2026, the owner).
# Runs ONLY the page builders and their own gates (build_site.py: CSP sweep, copy gates; qia_site.py) and prints every REFUSED/BREACH line.
# Exit 0 = the build gates pass, so a real ship_request.sh can go. Seconds-to-minutes, never the whole ship.
cd ~/forge/indahl-ai || exit 2
t0=$SECONDS; out=$(timeout 600 python3 build_site.py 2>&1); rc=$?
if echo "$out" | grep -q "a ship is running"; then echo "PREFLIGHT WAIT: a ship is running; rerun when it ends"; exit 3; fi
bad=$(echo "$out" | grep -E "REFUSED|BREACH|Traceback|Error:" | head -20)
echo "preflight_fast: build_site.py rc=$rc in $((SECONDS-t0))s"
if [ -n "$bad" ] || [ $rc -ne 0 ]; then echo "$bad"; echo "PREFLIGHT FAIL"; exit 1; fi
lg=$(cd ~/forge && timeout 300 python3 ledger/link_gate.py 2>&1); if echo "$lg" | grep -q "SHIP REFUSED"; then echo "$lg" | grep -E "DEAD|REFUSED" | head -10; echo "PREFLIGHT FAIL (link gate)"; exit 1; fi   # 7 Dec: the dead-link gate is a ship gate too
echo "PREFLIGHT PASS"
