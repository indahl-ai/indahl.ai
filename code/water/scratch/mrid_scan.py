"""For each 24-Month Study PDF: find printed Model Run IDs (all distinct values) and where they appear. Read-only."""
import pymupdf as fitz, sys, re, os, json, collections as C
pat = re.compile(r'model\s*run\s*id\s*[:=]?\s*([0-9OoIl]{3,5})', re.I)
out = {}
for f in sys.argv[1:]:
    try: doc = fitz.open(f)
    except Exception as e: out[os.path.basename(f)] = {'error': repr(e)}; continue
    ids = C.Counter()
    for p in doc:
        for m in pat.finditer(p.get_text()):
            ids[m.group(1).replace('O', '0').replace('o', '0').replace('I', '1').replace('l', '1')] += 1
    out[os.path.basename(f)] = {'pages': doc.page_count, 'mrids': dict(ids)}
json.dump(out, sys.stdout, indent=0)
