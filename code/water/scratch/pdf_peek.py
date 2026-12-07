import fitz, sys
for f in sys.argv[1:]:
    doc = fitz.open(f); print('=====', f, 'pages', doc.page_count)
    for i, p in enumerate(doc):
        t = p.get_text()
        if 'Mead' in t and ('Elevation' in t or 'ELEVATION' in t or 'Elev' in t):
            print('--- page', i + 1); print(t[:4000]); break
