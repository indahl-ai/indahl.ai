"""finding_rows.py (31 Dec 2026): a table inside a finding, as text. StarQ and ENTRIES.json take a finding's paragraphs, so a table would have been lost from both without a word.
rows(html) gives the same html with each table turned into one <p data-row> a row: the first cell, then every other cell after its column's heading. Used by starq_sync.py and papers/findings/entries.py."""
import html,re
end=lambda c:c.strip()+('' if re.search(r'[.!?]$',html.unescape(re.sub(r'<[^>]+>','',c)).strip()) else '.')
def table(m):
    R=[re.findall(r'<t([hd])\b[^>]*>(.*?)</t[hd]>',r,re.S) for r in re.findall(r'<tr\b[^>]*>(.*?)</tr>',m[0],re.S)]; H=[c for _,c in R[0]] if R and all(k=='h' for k,_ in R[0]) else []
    return ''.join('<p data-row>'+' '.join((H[i].strip()+': ' if i and i<len(H) else '')+end(c) for i,(_,c) in enumerate(r))+'</p>' for r in R[bool(H):])
def rows(b): return re.sub(r'<table\b.*?</table>',table,re.sub(r'<div class="t">\s*(<table\b.*?</table>)\s*</div>',r'\1',b,flags=re.S),flags=re.S)
