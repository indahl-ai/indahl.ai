#!/bin/bash
# deploy_heuremen_org.sh (26 Dec 2026): release heuremen.org pages by themselves. Like deploy_heuremen_com.sh: ship.sh also deploys
# indahl.ai, so a stale download over there was holding up a page here, and a page here would have carried unrelated indahl.ai changes live.
# Push to main is the deploy (heuremen.org/CLAUDE.md). The repo's own hooks stay on; this never uses --no-verify.
# Publishes ONLY the files named, and only if nothing else in the repo is changed. Writes ledger/heuremen_org_status.json for alerts_check.py.
#   bash ledger/deploy_heuremen_org.sh --check "what changed" file [file ...]   gates only
#   bash ledger/deploy_heuremen_org.sh "what changed" file [file ...]           gates, commit, push, live check
set -uo pipefail
if [ -z "${SITE_LOCK_HELD:-}" ]; then exec python3 "$(cd "$(dirname "$0")" && pwd)/site_lock.py" run --label "deploy_heuremen_org" -- bash "$0" "$@"; fi
B="$HOME/forge"; R="$B/heuremen.org"; ST="$B/ledger/heuremen_org_status.json"; CHECK=0; [ "${1:-}" = "--check" ] && { CHECK=1; shift; }
MSG="${1:?what changed}"; shift; [ $# -gt 0 ] || { echo "name the files"; exit 1; }
status() { [ $CHECK = 1 ] || python3 -c 'import json,sys,time; json.dump({"at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"ok":sys.argv[2]=="1","msg":sys.argv[3]},open(sys.argv[1],"w"))' "$ST" "$1" "$2"; }
die() { echo "HEUREMEN.ORG DEPLOY FAILED: $*"; status 0 "$*"; exit 1; }
cd "$R" || die "no heuremen.org folder"
# 30 Dec 2026: a run file that got renamed is taken out of the site in the same release. Only under runs/, and only a file the site repo already tracks.
# 31 Dec 2026: two sessions shipped the findings page minutes apart, and one build wiped the other's note. The page now goes out one way only.
case " $* " in *" findings.html "*|*" runs/"*) [ $CHECK = 1 ] || [ -n "${FINDINGS_SHIP:-}" ] || die "the findings page ships only through the shipping desk. Put your change in with papers/findings/ship_desk/desk.py put";; esac
KEEP=(); OUT=(); for f in "$@"; do if [ ! -e "$f" ] && [[ "$f" == runs/* ]] && git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then OUT+=("$f"); echo "to be taken out: $f"; else KEEP+=("$f"); fi; done; set -- "${KEEP[@]}"
XP=(); for f in "$@"; do [ -f "$f" ] || die "no file $f"; case "$f" in *.html|*.xml|*.pdf|*.txt|*.text|*.png) ;; runs/*.py|runs/*.json|runs/*.npz|runs/daily/*.zip|runs/raw/*.zip) ;; experiments/*/*.json|experiments/*/*.npz) XD=1 ;; experiments/*/*.py) XP+=("$f") ;; *) die "not a page file: $f";; esac; done
# 30 Dec 2026: a data file in experiments/ goes out only if every posted one matches our own run files (the three-box page had carried a cancelled job's files).
[ -z "${XD:-}" ] || python3 "$B/papers/findings/posted_data_check.py" || die "a posted data file does not match ours"
git fetch -q origin || die "git fetch failed"; [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || die "local main is not origin/main"
# 31 Dec 2026: 26 posted scripts named our own folders and could not be corrected, because every script here was refused. One already on the site may now change, if it holds nothing private.
[ ${#XP[@]} = 0 ] || python3 "$B/ledger/posted_scripts_check.py" "$R" "${XP[@]}" || die "a script under experiments/ may not go out"
OTHER=$(git status --porcelain -uall | cut -c4- | grep -v -x -F -f <(printf "%s\n" "$@" ${OUT[@]+"${OUT[@]}"}) || true); [ -z "$OTHER" ] || die "other changes in the repo: $(echo $OTHER | cut -c1-200)"
python3 "$B/ledger/house_terms.py" pending "$R" "$MSG" || die "house terms"
python3 "$R/tools/verify_hashes.py" >/dev/null || die "published hashes no longer verify"
python3 -I - "$R" "$@" <<'PY' || die "page check"
import os,re,sys
R=sys.argv[1]; bad=[]
for f in sys.argv[2:]:
    if not f.endswith('.html'): continue
    t=open(os.path.join(R,f),encoding='utf-8').read(); ids=set(re.findall(r'\bid="([^"]+)"',t))
    if re.search(r'(?i)\bjimm|\bbrigade\b|\bKory\b|\bNova\b|\bDraft\b',t): bad.append(f+': a house word')
    for h in re.findall(r'(?:href|src)="([^"]+)"',t):
        if h.startswith('#') and len(h)>1 and h[1:] not in ids: bad.append(f+': no anchor '+h)
        if h.startswith('/'):
            p=os.path.join(R,h.split('#')[0].split('?')[0].lstrip('/'))
            if not (os.path.exists(p) or os.path.exists(p+'.html')): bad.append(f+': no file '+h)
print('\n'.join(bad) or 'page check: clean'); sys.exit(bool(bad))
PY
# 30 Dec 2026: StarQ sat a day behind the findings page because nothing compared them. Now neither goes out unless they match word for word.
case " $* " in *" findings.html "*|*" starq/index.html "*) python3 "$B/ledger/starq_sync.py" --check || die "StarQ and the findings page differ";; esac
# 30 Dec 2026: 1.31 kept 82% after its recount said 83%, because the recount file was never compared with the page by machine. Now it is.
case " $* " in *" findings.html "*) python3 "$B/papers/findings/recount_vs_page.py" "$R/findings.html" "$B/papers/findings/recount_sentences.md" || die "a recounted number is not on the page";; esac
# 30 Dec 2026: thirty-odd findings led with counts that left out set-aside qubits and nothing compared the two counts. Now a left-out number is refused unless the finding says so.
case " $* " in *" findings.html "*) python3 "$B/papers/findings/entries.py" --write >/dev/null && python3 "$B/papers/findings/left_out_check/left_out_check.py" || die "a number comes from a count with qubits left out, or the check could not run";; esac
# 30 Dec 2026: 35 outside findings gained numbers after they were audited and nothing noticed. A number nobody checked against its paper is refused.
case " $* " in *" findings.html "*) python3 "$B/papers/findings/outside_numbers.py" || die "an outside finding has a number nobody checked against its paper";; esac
case " $* " in *" findings.html "*) python3 "$B/papers/findings/number_ties/ties.py" || die "a number on the page no longer matches the printout it came from";; esac
case " $* " in *" findings.html "*) python3 "$B/papers/findings/planned_check.py" "$R/findings.html" || die "a finding says it was not planned and no plan was read";; esac
case " $* " in *" findings.html "*) python3 "$B/papers/findings/links_check.py" || die "a finding of ours has no results link";; esac
# 30 Dec 2026: raw zips go out now, and the page rules cannot see inside one.
case " $* " in *" runs/"*) python3 "$B/papers/findings/runs_scan.py" || die "a private word in a run file";; esac
SG=$(python3 "$B/heuremen-specbook/site_gate.py" 2>&1 || true); for f in "$@"; do echo "$SG" | grep -F "heuremen.org/$f:" && die "the page rules (site_gate.py) refuse $f"; done; echo "$SG" | tail -1
python3 "$B/ledger/runs_private_scan.py" "$R" "$@" || die "a run file carries a private word"
# 31 Dec 2026: ship 76 passed its dry run and then stopped at git add, over a posted script in a folder .gitignore covers. A file git already has goes in as an update; a new one there is still refused. The dry run rehearses it.
stage(){ local D=() T=() N=() f; while [ "$1" != -- ]; do D+=("$1"); shift; done; shift; for f in "$@"; do if git ls-files --error-unmatch -- "$f" >/dev/null 2>&1; then T+=("$f"); else N+=("$f"); fi; done; [ ${#T[@]} = 0 ] || git add ${D[@]+"${D[@]}"} -u -- "${T[@]}" || return 1; [ ${#N[@]} = 0 ] || git add ${D[@]+"${D[@]}"} -- "${N[@]}" || return 1; }
stage -n -- "$@" >/dev/null || die "git add would refuse a file"
[ $CHECK = 1 ] && { echo "heuremen.org: gates clean, nothing pushed"; exit 0; }
# 30 Dec 2026: run files come from our working folders, so every one is read for house words and account numbers before it goes out.
stage -- "$@" || die "git add"
[ ${#OUT[@]} = 0 ] || git rm -q --cached -- "${OUT[@]}" || die "git rm"
if git diff --cached --quiet; then echo "heuremen.org: nothing new to commit"
else git -c "user.name=Heuremen LLC" -c user.email=349448817+indahl-ai@users.noreply.github.com commit -q -m "$MSG" || { git reset -q; die "commit refused"; }; fi
git push -q origin main 2>&1 | tail -5; [ "${PIPESTATUS[0]}" = 0 ] || die "push refused"
# many run files: check them eight at a time, each against its own local bytes
if [ $# -gt 40 ]; then export V=$$; printf '%s\0' "$@" | xargs -0 -P 8 -n 1 bash -c 'for i in $(seq 1 40); do [ "$(curl -sfL -m 60 "https://heuremen.org/$0?v=$i$V" | shasum -a 256)" = "$(shasum -a 256 < "$0")" ] && exit 0; sleep 10; done; echo "NOT LIVE $0"; exit 1' || die "a run file is not live"; status 1 "verified $(git rev-parse --short HEAD)"; echo "heuremen.org: deployed and verified"; exit 0; fi
for f in "$@"; do u="$f"; [ "$f" = index.html ] && u=""; G=""
  for i in $(seq 1 24); do [ "$(curl -sfL -m 20 "https://heuremen.org/$u?v=$i$$" | shasum -a 256)" = "$(shasum -a 256 < "$f")" ] && { G=ok; break; }; sleep 10; done
  [ "$G" = ok ] && echo "  live: https://heuremen.org/$u" || die "live https://heuremen.org/$u is not the local file"; done
status 1 "verified $(git rev-parse --short HEAD)"; echo "heuremen.org: deployed and verified"
