import fitz, sys
f = sys.argv[1]; doc = fitz.open(f)
for i, p in enumerate(doc):
    t = p.get_text(); first = ' | '.join(l.strip() for l in t.split('\n')[:6] if l.strip())
    print(i + 1, len(t), first[:200])
