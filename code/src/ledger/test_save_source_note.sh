#!/bin/bash
# test_save_source_note.sh (1 Jan 2027): save_source.sh must SAY when Play Kit files have changed and it did not commit them.
# Cause it guards: run by hand it only pushes the Play Kit, printed "push only ... every source repo saved", and a session reported a fix as saved that was not.
# Runs the real note out of save_source.sh against a small made-up repo. Touches no house repo and pushes nothing.
S="${1:-$(cd "$(dirname "$0")" && pwd)/save_source.sh}"; T=$(mktemp -d); bad=0
ok() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1 :: wanted $3, got $2"; bad=1; fi; }
fn=$(sed -n '/^qpk_note()/,/^}/p' "$S"); [ -n "$fn" ] || { echo "FAIL save_source.sh has no qpk_note"; exit 1; }
eval "$fn"
B="$T/tree"; QG="$T/git"; K="$B/cloudflare-workers/quantumplaykit/tools"; mkdir -p "$K"
g() { git --git-dir="$QG" --work-tree="$B" -c user.name=t -c user.email=t@example.com "$@"; }
git init -q --bare "$QG"; git --git-dir="$QG" config core.bare false
echo one > "$K/a.py"; echo one > "$K/b.py"; (cd "$B" && g add -A . && g commit -q -m first)
ok "nothing changed: no note" "$(cd "$B" && qpk_note | wc -l | tr -d ' ')" 0
echo two > "$K/a.py"; echo new > "$K/c.py"
out=$(cd "$B" && qpk_note)
ok "a changed file and a new file: says NOT COMMITTED and counts both" "$(echo "$out" | grep -c 'NOT COMMITTED: 2 Play Kit files')" 1
ok "names them" "$(echo "$out" | grep -c 'a.py.*c.py')" 1
ok "says what does commit them" "$(echo "$out" | grep -c 'tools/ship.sh')" 1
ok "a note, so it never uses the word the ship stops on" "$(echo "$out" | grep -c 'FAILED')" 0
for i in $(seq 1 30); do echo x > "$K/n$i.py"; done
ok "thirty more: still one short line" "$(cd "$B" && qpk_note | awk 'length>400' | wc -l | tr -d ' ')" 0
ok "it is called where the script only pushes, not inside a ship" "$(grep -c 'push only (commits come from ship.sh)' "$S"),$(grep -c 'qpk_note' "$S" | awk '{print ($1>=2)}')" "1,1"
[ $bad = 0 ] && echo "SAVE NOTE TESTS OK 7" || echo "SAVE NOTE TESTS FAIL"; exit $bad
