import fitz, sys, re
pat = re.compile(sys.argv[1], re.I)
for f in sys.argv[2:]:
    doc = fitz.open(f)
    for i, p in enumerate(doc):
        for m in pat.finditer(p.get_text()):
            s = p.get_text(); print(f.split('/')[-1], 'p%d' % (i + 1), repr(s[max(0, m.start() - 80): m.end() + 80]))
