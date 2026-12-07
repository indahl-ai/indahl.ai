import fitz, sys
doc = fitz.open(sys.argv[1]); out = open(sys.argv[2], 'w')
for i, p in enumerate(doc): out.write('\n=== page %d ===\n' % (i + 1) + p.get_text())
print(sys.argv[1], doc.page_count)
