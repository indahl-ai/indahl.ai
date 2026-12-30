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
for f in "$@"; do [ -f "$f" ] || die "no file $f"; case "$f" in *.html|*.xml|*.pdf|*.txt|*.text|*.png) ;; *) die "not a page file: $f";; esac; done
git fetch -q origin || die "git fetch failed"; [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || die "local main is not origin/main"
OTHER=$(git status --porcelain | cut -c4- | grep -v -x -F -f <(printf '%s\n' "$@") || true); [ -z "$OTHER" ] || die "other changes in the repo: $(echo $OTHER | cut -c1-200)"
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
SG=$(python3 "$B/heuremen-specbook/site_gate.py" 2>&1 || true); for f in "$@"; do echo "$SG" | grep -F "heuremen.org/$f:" && die "the page rules (site_gate.py) refuse $f"; done; echo "$SG" | tail -1
[ $CHECK = 1 ] && { echo "heuremen.org: gates clean, nothing pushed"; exit 0; }
git add -- "$@" || die "git add"
if git diff --cached --quiet; then echo "heuremen.org: nothing new to commit"
else git -c "user.name=Heuremen LLC" -c user.email=349448817+indahl-ai@users.noreply.github.com commit -q -m "$MSG" || { git reset -q; die "commit refused"; }; fi
git push -q origin main 2>&1 | tail -5; [ "${PIPESTATUS[0]}" = 0 ] || die "push refused"
for f in "$@"; do u="$f"; [ "$f" = index.html ] && u=""; G=""
  for i in $(seq 1 24); do [ "$(curl -sfL -m 20 "https://heuremen.org/$u?v=$i$$" | shasum -a 256)" = "$(shasum -a 256 < "$f")" ] && { G=ok; break; }; sleep 10; done
  [ "$G" = ok ] && echo "  live: https://heuremen.org/$u" || die "live https://heuremen.org/$u is not the local file"; done
status 1 "verified $(git rev-parse --short HEAD)"; echo "heuremen.org: deployed and verified"
