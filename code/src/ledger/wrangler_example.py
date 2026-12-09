#!/usr/bin/env python3
"""wrangler_example.py <wrangler.toml> <out wrangler.example.toml>: the public, runnable stand-in for the worker's private config (Downloader,
9 Dec 2026; the owner). Every resource id, account id and email address is replaced by a
placeholder; structure, bindings and names are kept. Exits 1 if anything that looks like an address or a long hex id survives."""
import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
KEYS = r'(id|database_id|preview_id|account_id|zone_id|destination_address|INQUIRY_TO|INQUIRY_FROM|[A-Z_]*EMAIL[A-Z_]*|[A-Z_]*_TO|[A-Z_]*_FROM)'
s = re.sub(r'(?m)^(\s*' + KEYS + r'\s*=\s*)"[^"]*"', lambda m: m.group(1) + '"<%s>"' % m.group(2).lower(), s)
# 9 Dec 2026: the same keys inside inline tables (kv_namespaces = [{ binding = "LIVE", id = "..." }]), which the line-start rule missed
s = re.sub(r'(?<![\w-])(' + KEYS + r')(\s*=\s*)"(?!<)[^"]*"', lambda m: m.group(1) + m.group(3) + '"<%s>"' % m.group(1).lower(), s)
s = re.sub(r'[\w.+-]+@[\w-]+\.[\w.-]+', '<email>', s)
s = '# wrangler.example.toml: the live config with every id and address replaced by a placeholder. Fill in your own to run this worker.\n' + s
left = re.findall(r'[\w.+-]+@[\w-]+\.\w+|\b[0-9a-f]{24,}\b', s)
if left:
    sys.exit('REFUSED: %d id/address-like value(s) left' % len(left))
open(out, 'w', encoding='utf-8').write(s)
