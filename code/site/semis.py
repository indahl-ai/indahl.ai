"""semis.py (28 Nov 2026): house rule, no semicolons in our own copy (the designer's FW-060 pass counted 453 across the two sites, most of them in
record text, not templates). Both site builds pass every page through unsemi() last. In visible text only (never inside <pre>, <code>,
<script>, <style>, <textarea>, <blockquote>, <q>, an attribute, or quoted source text in curly or straight quotes):
  a semicolon inside parentheses becomes a comma,
  any other "; " ends the sentence: ". ", and a lowercase letter after it is capitalized.
An HTML entity (&amp; &rsquo; ...) is never touched."""
import re
_SKIP = re.compile(r'(<(pre|code|script|style|textarea|blockquote|q)\b[^>]*>.*?</\2>)', re.S | re.I)
_TAG = re.compile(r'(<[^>]+>)')
_FUNC = set('the a an it its this that these those there they we no not all every each both one two three four five six seven eight nine ten some most many any none only in on at for with from by of to as if when where while but and or so then also here which who what how why other another such same'.split())
_QUOTE = re.compile(r'(“[^”]{0,800}”|&ldquo;.{0,800}?&rdquo;|"[^"<>]{0,800}")', re.S)
def _fix_text(s, depth):
    out = []
    i = 0
    for part in _QUOTE.split(s):
        if _QUOTE.fullmatch(part or ''):
            out.append(part); continue
        buf = []; j = 0
        while j < len(part):
            ch = part[j]
            if ch == '(': depth += 1
            elif ch == ')' and depth: depth -= 1
            if ch == ';' and j + 1 < len(part) and part[j + 1] == ' ' and not re.search(r'&[#\w]+$', ''.join(buf)[-10:]):
                if depth:
                    buf.append(','); j += 1; continue
                buf.append('.'); buf.append(' '); j += 2
                _w = re.match(r'[a-z]+(?=[\s,]|$)', part[j:])   # capitalize only a common function word; a chip, code or name keeps its case
                if _w and _w.group(0) in _FUNC: buf.append(part[j].upper()); j += 1
                continue
            buf.append(ch); j += 1
        out.append(''.join(buf))
    return ''.join(out), depth
def unsemi(page):
    if ';' not in page: return page
    pieces = _SKIP.split(page); res = []; k = 0
    while k < len(pieces):
        p = pieces[k]
        if k + 2 < len(pieces) + 1 and _SKIP.fullmatch(p or ''):
            res.append(p); k += 2; continue   # the skipped block and its captured tag name
        segs = _TAG.split(p); depth = 0
        for n, sg in enumerate(segs):
            if n % 2 == 1 or not sg: continue
            segs[n], depth = _fix_text(sg, depth)
        res.append(''.join(segs)); k += 1
    return ''.join(res)
def count_visible(page):
    body = _SKIP.sub(' ', page); body = _TAG.sub(' ', body); body = _QUOTE.sub(' ', body)
    body = re.sub(r'&[#\w]+;', ' ', body)
    return len(re.findall(r';\s', body))
