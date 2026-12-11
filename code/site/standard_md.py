"""standard_md.py (23 Nov 2026): renders the Heuremen Standard's STANDARD.md into HTML for indahl.ai/standard and quantumidleaudit.com/standard.
One source: the STANDARD.md in the files folder that faultsguards/CURRENT.json names (the same file indahl.ai serves at /standard/STANDARD.md).
Nothing is retyped: every heading, paragraph, list item and link is the file's own text, escaped. The H1 is left to the page hero.
Anchors: one per section (#scope, #terms, #how-to-read, #codes, #faults, #outcomes, #guards, #requirements, #versioning, #citation,
#provenance, #changes), one per subsection (#family-i, #part-i, #s6-1) and one per entry id (#QIA-F1, #FLT-01, #GRD-01, #REQ-01).
No inline script and no style attributes: each site passes its own class names.
  render(cls) -> (toc_html, body_html, n_sections)"""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FORGE = os.path.dirname(HERE)
CUR = json.load(open(os.path.join(FORGE, 'faultsguards', 'CURRENT.json'), encoding='utf-8'))
SRC = os.path.join(FORGE, CUR['files_dir'], 'STANDARD.md')
SEC_IDS = {'1': 'scope', '2': 'terms', '3': 'how-to-read', '4': 'codes', '5': 'faults', '6': 'outcomes', '7': 'guards',
           '8': 'requirements', '9': 'versioning', '10': 'citation', '11': 'provenance', 'Changes': 'changes'}
URL = re.compile(r'https?://[^\s<>()]+[^\s<>().,:]')
ENTRY = re.compile(r'^\*\*((?:FLT|GRD|REQ)-\d+)\b')


def _inline(s, cls):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return URL.sub(lambda m: '<a%s href="%s">%s</a>' % (_attr(cls.get('a', '')), m.group(0), m.group(0)), s)


def _attr(c):
    return ' class="%s"' % c if c else ''


def _sub_id(title):
    m = re.match(r'(QIA-F\d+)\b', title)
    if m: return m.group(1)
    m = re.match(r'(Family|Part) ([IVX]+)\.', title)
    if m: return '%s-%s' % (m.group(1).lower(), m.group(2).lower())
    m = re.match(r'(\d+)\.(\d+)\b', title)
    if m: return 's%s-%s' % (m.group(1), m.group(2))
    return re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')[:40]


def render(cls=None, src=SRC):
    """cls: optional class names, keys h2 h3 p ul ol li a toc entry"""
    cls = cls or {}
    # 7 Dec 2026 (owner: "it's ours, on our site ... why's it here"): every test in the Standard is the house's own, so the page drops the
    # redundant "Test source: Heuremen LLC test" (an exception to the 23 Nov verbatim rule, by his word). The stamped file and the
    # released PDFs are untouched and still carry it.
    lines = re.sub(r'(?m)^Test source: Heuremen LLC test\.?[ \t]*\n?| ?Test source: Heuremen LLC test\.?', '', open(src, encoding='utf-8').read()).split('\n')
    out, toc, para, lst, ids = [], [], [], None, set()

    def flush_para():
        if not para: return
        txt = ' '.join(para); para.clear()
        m = ENTRY.match(txt); pid = m.group(1) if m else None
        if pid:
            assert pid not in ids, 'duplicate anchor ' + pid
            ids.add(pid)
        out.append('<p%s%s>%s</p>' % (' id="%s"' % pid if pid else '', _attr(cls.get('entry' if pid else 'p', '')), _inline(txt, cls)))

    def flush_list():
        nonlocal lst
        if lst is None: return
        tag, items = lst; lst = None
        out.append('<%s%s>%s</%s>' % (tag, _attr(cls.get(tag, '')), ''.join('<li%s>%s</li>' % (_attr(cls.get('li', '')), _inline(i, cls)) for i in items), tag))

    for ln in lines:
        if ln.startswith('# '):
            flush_para(); flush_list(); continue   # the title: the page hero carries it
        m = re.match(r'^(#{2,3}) (.+)$', ln)
        if m:
            flush_para(); flush_list()
            title = m.group(2).strip()
            if m.group(1) == '##':
                k = re.match(r'(\d+)\.', title); k = k.group(1) if k else title
                sid = SEC_IDS[k]; toc.append((sid, title))
                out.append('<h2 id="%s"%s>%s</h2>' % (sid, _attr(cls.get('h2', '')), _inline(title, cls)))
            else:
                sid = _sub_id(title)
                assert sid not in ids, 'duplicate anchor ' + sid
                out.append('<h3 id="%s"%s>%s</h3>' % (sid, _attr(cls.get('h3', '')), _inline(title, cls)))
            ids.add(sid); continue
        m = re.match(r'^(- |\d+\. )(.*)$', ln)
        if m:
            flush_para(); tag = 'ul' if m.group(1) == '- ' else 'ol'
            if lst is None or lst[0] != tag: flush_list(); lst = (tag, [])
            lst[1].append(m.group(2)); continue
        if not ln.strip():
            flush_para(); flush_list(); continue
        flush_list(); para.append(ln.strip())
    flush_para(); flush_list()
    assert len(toc) == len(SEC_IDS), 'STANDARD.md sections changed: %r' % [t for _, t in toc]
    toc_html = '<ol%s>%s</ol>' % (_attr(cls.get('toc', '')), ''.join('<li><a href="#%s">%s</a></li>' % (i, html.escape(re.sub(r'^\d+\.\s*', '', t))) for i, t in toc))
    return toc_html, '\n'.join(out), len(toc)


# 11 Dec 2026 (the owner, word for word): site copy above the released crosswalk text, the same on both sites. It is not part of the released file.
CROSSWALK_LEAD = ("The Heuremen Standard is free to read, use and check, and always will be. We map only to frameworks anyone can read for free, such as NIST AI RMF 1.0, "
                  "so every mapping can be checked by the person relying on it. Standards that keep safety behind a paywall can't be checked by the people they're meant to protect.")


def render_crosswalk(cls=None, src=None):
    """11 Dec 2026 (the owner): the NIST AI RMF crosswalk as a page on both sites, from the CROSSWALK.md that the files folder CURRENT.json names
    (the same file served raw at /standard/CROSSWALK.md). Nothing is retyped: every paragraph, table row and list item is the file's own text,
    escaped, in the file's own order. An id cell (QIA-F1, FLT-01) is the anchor of its row. The H1 is left to the page hero.
      render_crosswalk(cls) -> (title, body_html); cls keys: h2 p ul li a wrap table"""
    cls = cls or {}
    src = src or os.path.join(FORGE, CUR['files_dir'], 'CROSSWALK.md')
    lines = open(src, encoding='utf-8').read().split('\n')
    title = next(l[2:].strip() for l in lines if l.startswith('# '))
    out, para, lst, tab, ids = [], [], [], [], set()
    n_rows = [0]

    def flush():
        if para:
            out.append('<p%s>%s</p>' % (_attr(cls.get('p', '')), _inline(' '.join(para), cls))); para.clear()
        if lst:
            out.append('<ul%s>%s</ul>' % (_attr(cls.get('ul', '')), ''.join('<li%s>%s</li>' % (_attr(cls.get('li', '')), _inline(i, cls)) for i in lst))); lst.clear()
        if tab:
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in tab]; tab.clear()
            head, body = rows[0], [r for r in rows[2:]]
            assert all(set(c) <= set('-: ') for c in rows[1]), 'crosswalk table has no separator row'
            assert all(len(r) == len(head) for r in body), 'crosswalk row width differs from its header'
            trs = []
            for r in body:
                rid = r[0] if re.fullmatch(r'(?:QIA-F|FLT-)\d+', r[0]) else None
                if rid:
                    assert rid not in ids, 'duplicate anchor ' + rid
                    ids.add(rid)
                trs.append('<tr%s>%s</tr>' % (' id="%s"' % rid if rid else '', ''.join('<td>%s</td>' % _inline(c, cls) for c in r)))
            n_rows[0] += len(body)
            out.append('<div%s><table%s><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                _attr(cls.get('wrap', '')), _attr(cls.get('table', '')), ''.join('<th>%s</th>' % _inline(c, cls) for c in head), ''.join(trs)))

    for ln in lines:
        if ln.startswith('# '): flush(); continue
        m = re.match(r'^## (.+)$', ln)
        if m:
            flush(); t = m.group(1).strip(); sid = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
            assert sid not in ids, 'duplicate anchor ' + sid
            ids.add(sid); out.append('<h2 id="%s"%s>%s</h2>' % (sid, _attr(cls.get('h2', '')), _inline(t, cls))); continue
        if ln.startswith('|'):
            if para or lst: flush()
            tab.append(ln); continue
        if ln.startswith('- '):
            if para or tab: flush()
            lst.append(ln[2:]); continue
        if not ln.strip(): flush(); continue
        if tab or lst: flush()
        para.append(ln.strip())
    flush()
    # the page must carry every table row and list item the file has
    raw = open(src, encoding='utf-8').read().split('\n')
    want_rows = sum(1 for l in raw if l.startswith('|')) - 2 * sum(1 for i, l in enumerate(raw) if l.startswith('|') and (i == 0 or not raw[i - 1].startswith('|')))
    assert n_rows[0] == want_rows, 'crosswalk rows: page %d, file %d' % (n_rows[0], want_rows)
    assert sum(1 for l in raw if l.startswith('- ')) == sum(x.count('<li') for x in out), 'crosswalk list items differ from the file'
    return title, '\n'.join(out)


if __name__ == '__main__':
    t, b, n = render()
    print('%d sections, %d characters of HTML from %s' % (n, len(b), os.path.relpath(SRC, FORGE)))


def process(base='/standard/', details_cls='stdproc', a_cls=None, crosswalk='/standard/crosswalk'):
    """9 Dec 2026 (the owner: the Standards match EXACTLY on both sites, only the colours differ): the Process fold, one source for both builds.
    The statuses and reading outcomes come from the machine-readable record CURRENT.json names; the file links point at the files indahl.ai
    serves (base). Only the classes (skin) differ between the sites."""
    e = html.escape
    sd = json.load(open(os.path.join(FORGE, CUR['files_dir'], CUR['json_file']), encoding='utf-8'))
    a = (lambda href, t: '<a%s href="%s">%s</a>' % (' class="%s"' % a_cls if a_cls else '', e(href), t))
    return ('<details class="%s"><summary>Process</summary>' % details_cls +
            '<p>Each code and fault is read as ' + ', '.join(e(x['id']) for x in sd['statuses']) + '. Each reading is ' + ', '.join(e(x['id']) for x in sd['reading_outcomes']) + '.</p>'
            '<p>Full text with every test: ' + a(base + 'STANDARD.md', 'STANDARD.md') + '. Machine-readable: ' + a(base + 'standard_v1.json', 'standard_v1.json') +
            ' (' + a(base + 'standard_v1.schema.json', 'schema') + '). NIST AI RMF crosswalk: ' + a(crosswalk, 'Crosswalk') + ' (raw file: ' + a(base + 'CROSSWALK.md', 'CROSSWALK.md') + ')' +
            '. Record: ' + a('https://doi.org/' + CUR['doi'], 'doi:' + e(CUR['doi'])) + '. ' + a(base + 'SHA256SUMS.txt', 'Checksums') + '.</p></details>')
