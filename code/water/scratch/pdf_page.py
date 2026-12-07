import fitz, sys
doc = fitz.open(sys.argv[1]); print(doc[int(sys.argv[2]) - 1].get_text())
