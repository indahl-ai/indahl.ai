#!/bin/bash
# deploy_heuremen_com.sh (22 Dec 2026): the one way heuremen.com (static worker heuremen-home) is released. Kept apart from ship.sh so a
# failure here cannot leave indahl.ai half shipped (Seat, 22 Dec). Deploys when public/ or wrangler.toml changed, then checks the live PDF
# against the Zenodo md5 and the RESEARCH card. Writes ledger/heuremen_com_status.json, which watch/alerts_check.py reads.
#   bash ledger/deploy_heuremen_com.sh          deploy if changed, verify
#   bash ledger/deploy_heuremen_com.sh --check  say what it would do; no deploy, no status write
set -uo pipefail
B="$HOME/forge"; H="$B/cloudflare-workers/heuremen-home"; ST="$B/ledger/heuremen_com_status.json"
MD5=2babb278a002d1c4f2dcb33d6f3dd29f; DOI=10.5281/zenodo.25495603; CHECK=0; [ "${1:-}" = "--check" ] && CHECK=1
status() { [ $CHECK = 1 ] || python3 -c 'import json,sys,time; json.dump({"at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"ok":sys.argv[2]=="1","msg":sys.argv[3]},open(sys.argv[1],"w"))' "$ST" "$1" "$2"; }
die() { echo "HEUREMEN.COM DEPLOY FAILED: $*"; status 0 "$*"; exit 1; }
cd "$H" || die "no heuremen-home folder"
[ "$(md5 -q public/the-heuremen.pdf)" = "$MD5" ] || die "local PDF is not the Zenodo file"
grep -q "$DOI" public/index.html || die "local page has no $DOI"
python3 "$B/ledger/house_terms.py" folder "$H/public" || die "house name in heuremen-home/public (house_terms.py folder)"
HN=$(find public wrangler.toml -type f ! -name '*.bak*' -print0 | sort -z | xargs -0 shasum | shasum | cut -c1-16)
if [ "$(cat .last_deploy.sha 2>/dev/null)" = "$HN" ]; then echo "heuremen.com: unchanged, verifying live"
elif [ $CHECK = 1 ]; then echo "heuremen.com: would deploy ($HN)"; exit 0
else
  CFT=$(security find-generic-password -s cloudflare-api-token-ship -w 2>/dev/null) || CFT=""
  if [ -n "$CFT" ]; then OUT=$(CLOUDFLARE_API_TOKEN="$CFT" CLOUDFLARE_ACCOUNT_ID=<cloudflare-account-id> npx wrangler deploy 2>&1); R=$?
  else echo "  no ship token in keychain: wrangler uses its own login"; OUT=$(npx wrangler deploy 2>&1); R=$?; fi
  unset CFT
  echo "$OUT" | grep -i -E "deployed|uploaded|version id|error" | grep -v -i token | tail -6
  [ $R -eq 0 ] || die "wrangler deploy exit $R: $(echo "$OUT" | grep -i -m1 error | grep -v -i token | cut -c1-200)"
  echo "$HN" > .last_deploy.sha
fi
T=$(mktemp -d /tmp/hcom.XXXXXX)
for i in 1 2 3 4 5 6 7 8 9 10; do
  P=""; C=""
  curl -sfL "https://heuremen.com/the-heuremen.pdf?v=$i$$" -o "$T/p.pdf" && [ "$(md5 -q "$T/p.pdf")" = "$MD5" ] && P=ok
  curl -sfL "https://heuremen.com/?v=$i$$" -o "$T/i.html" && grep -q "<h3>The Heuremen</h3>" "$T/i.html" && grep -q "$DOI" "$T/i.html" && C=ok
  [ "$P$C" = okok ] && break
  sleep 6
done
rm -rf "$T"
[ "$P" = ok ] || die "live https://heuremen.com/the-heuremen.pdf is not the Zenodo file"
[ "$C" = ok ] || die "live heuremen.com has no RESEARCH card with the DOI"
# 25 Dec 2026: every sub-page is checked live too (only the PDF and the front card were)
for d in starq; do
  [ -f "$H/public/$d/index.html" ] || die "local page $d is missing"
  G=""; for i in 1 2 3 4 5 6; do [ "$(curl -sfL "https://heuremen.com/$d/?v=$i$$" | md5 -q)" = "$(md5 -q "$H/public/$d/index.html")" ] && { G=ok; break; }; sleep 5; done
  [ "$G" = ok ] || die "live https://heuremen.com/$d/ is not the local page"
done
# 26 Dec 2026: StarQA and Wavestack taken down on the owner's word (files in heuremen-home/taken_down_20261226). Both must land on the findings page, and nothing may link to them.
for d in starqa wavestack; do
  [ ! -e "$H/public/$d" ] || die "$d is back in public: the owner took it down 26 Dec"
  ! grep -rqE "href=\"/$d" "$H/public" --include='*.html' || die "a page still links to /$d/"
  G=""; for i in 1 2 3 4 5 6; do [ "$(curl -sL -o /dev/null -w '%{url_effective}' "https://heuremen.com/$d/?v=$i$$" | cut -d'?' -f1)" = "https://heuremen.org/findings.html" ] && { G=ok; break; }; sleep 5; done
  [ "$G" = ok ] || die "https://heuremen.com/$d/ does not go to the findings page"
done
# 26 Dec 2026: the Findings PDF, live bytes against ours
if [ -f "$H/public/heuremen-findings.pdf" ]; then G=""
  for i in 1 2 3 4 5 6; do [ "$(curl -sfL "https://heuremen.com/heuremen-findings.pdf?v=$i$$" | md5 -q)" = "$(md5 -q "$H/public/heuremen-findings.pdf")" ] && { G=ok; break; }; sleep 5; done
  [ "$G" = ok ] || die "live https://heuremen.com/heuremen-findings.pdf is not the local file"
fi
echo "heuremen.com: live PDF matches Zenodo md5, RESEARCH card present"; status 1 "verified $HN"
