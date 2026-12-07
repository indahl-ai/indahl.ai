#!/usr/bin/env python3
"""build_page.py (12 Nov 2026, copied to standard_2_1 on 21 Nov 2026, to standard_2_1_1 on 23 Nov 2026): renders STANDARD.md, CHECKLIST.md and CROSSWALK.md of this folder into the /standard page body (standard_page.json) and copies the files to public/standard/. CURRENT.json files_dir names the folder whose copy runs."""
import re, os, re, json, html, shutil
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PUB = os.path.expanduser('~/forge/cloudflare-workers/heuremen-door/public/standard')
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t); t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return re.sub(r'(https?://[^\s<)]+[^\s<).,])', r'<a href="\1">\1</a>', t)
def md(text, skip_h1=True):
    out, para, lst, tbl = [], [], [], []
    def flush():
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>'); para.clear()
        if lst: out.append('<ul>' + ''.join('<li>' + inline(x) + '</li>' for x in lst) + '</ul>'); lst.clear()
        if tbl:
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in tbl if not re.match(r'^\|[\s\-|]+\|$', r.strip())]
            out.append('<div class="scroll"><table class="mtx"><thead><tr>' + ''.join('<th>' + inline(c) + '</th>' for c in rows[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + inline(c) + '</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>'); tbl.clear()
    for l in text.split('\n'):
        if l.startswith('|'): para and flush(); tbl.append(l); continue
        elif tbl: flush()
        m = re.match(r'^(#{1,4}) (.*)', l)
        if m:
            flush(); n = len(m.group(1))
            if n == 1 and skip_h1: continue
            out.append('<h%d>%s</h%d>' % (min(n + 1, 4), inline(m.group(2)), min(n + 1, 4))); continue
        if re.match(r'^\s*[-*] ', l): (para and flush()); lst.append(re.sub(r'^\s*[-*] ', '', l)); continue
        if not l.strip(): flush(); continue
        if lst: lst[-1] += ' ' + l.strip()
        else: para.append(l.strip())
    flush(); return ''.join(out)
C = json.load(open(os.path.join(os.path.dirname(H), 'CURRENT.json'), encoding='utf-8'))   # 21 Nov 2026: name, version and DOI from faultsguards/CURRENT.json
os.makedirs(PUB, exist_ok=True)
files = ['STANDARD.md', 'standard_v1.json', 'standard_v1.schema.json', 'CHECKLIST.md', 'CROSSWALK.md', 'SHA256SUMS.txt'] + (['SHA256SUMS.txt.ots'] if os.path.exists(os.path.join(H, 'SHA256SUMS.txt.ots')) else [])
for f in files: shutil.copy(os.path.join(H, f), os.path.join(PUB, f))
dl = '<p class="crumb">Download: ' + ' &middot; '.join('<a href="/standard/%s">%s</a>' % (f, f) for f in files) + ' &middot; <a href="https://doi.org/%s">DOI %s</a> (<a href="https://doi.org/%s">all versions</a>) &middot; ' % (C['doi'], C['doi'], C['concept_doi']) + '<a href="https://github.com/Heuremen-LLC/faultsguards">Python package</a></p>'
body = dl + md(re.sub(r'(?m)^Test source: Heuremen LLC test\.?[ \t]*\n?| ?Test source: Heuremen LLC test\.?', '', open(os.path.join(H, 'STANDARD.md')).read()))   # 7 Dec 2026 (the owner): every test is ours; the web page drops the redundant line (the frozen release files keep it) + '<h2>Conformance checklist</h2>' + md(open(os.path.join(H, 'CHECKLIST.md')).read()) + '<h2>Crosswalk to the NIST AI Risk Management Framework</h2>' + md(open(os.path.join(H, 'CROSSWALK.md')).read())
json.dump({'body': body}, open(os.path.join(H, 'web', 'standard_page.json'), 'w'), ensure_ascii=False)
print('standard page', len(body), 'chars')
