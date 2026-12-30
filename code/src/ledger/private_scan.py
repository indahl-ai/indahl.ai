#!/usr/bin/env python3
"""private_scan.py: refuses an upload that carries an account number, a key, a home folder or a private address. Reads names and contents, and opens zip, npz, tar, gz and PDF files, members' names included.
  python3 ledger/private_scan.py FILE_OR_FOLDER ...     prints each hit with the value masked; exit 1 on any hit or on a file it can't open
zenodo_release.py runs it before every draft (30 Dec 2026: Zenodo parts 3 to 5 went out with our AWS account number, mostly in folder names)."""
import sys,os,re,io,json,zipfile,tarfile,gzip,glob
HOME=os.path.expanduser('~'); ROOT=HOME+'/forge'
def known():
    k=set()
    for f in [ROOT+'/experts/rigetti/DECEMBER/LEDGER.jsonl']+glob.glob(ROOT+'/experts/rigetti/**/*SENT*.json',recursive=True)[:200]:
        try: k|=set(re.findall(rb'arn:aws[\w-]*:[\w-]+:[\w-]*:(\d{12}):',open(f,'rb').read()))
        except OSError: pass
    return k
IDS=known()
PAT=[('AWS account in an address',rb'arn:aws[\w-]*:[\w-]*:[\w-]*:\d{12}\b'),('AWS account in a bucket or folder name',rb'(?:amazon-braket|braket|aws)[\w.-]{0,60}?[-_/]\d{12}(?!\d)'),('AWS key',rb'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),('private key',rb'-----BEGIN [A-Z ]*PRIVATE KEY'),('IBM instance address',rb'crn:v1:[\w:-]+:a/[0-9a-f]{32}'),('token',rb'(?i)\b(?:api[_-]?key|token|secret)["\']?\s*[:=]\s*["\'][A-Za-z0-9_\-.]{24,}["\']'),('home folder',re.escape(HOME.encode())),('private mail address',rb'[\w.+-]+@(?:gmail|icloud|yahoo|hotmail|outlook)\.com')]+[('our AWS account number',rb'(?<!\d)'+i+rb'(?!\d)') for i in sorted(IDS)]
def hits(b,where,out):
    for n,p in PAT:
        c=len(re.findall(p,b)); c and out.append((where,n,c))
def scan(name,b,out,depth=0):
    hits(name.encode(),name[-90:]+' [NAME]',out); hits(b,name[-90:],out)
    if depth>4: out.append((name[-90:],'nested too deep to open',1)); return
    try:
        if b[:4]==b'PK\x03\x04':
            z=zipfile.ZipFile(io.BytesIO(b)); [scan(name+'!'+i.filename,z.read(i),out,depth+1) for i in z.infolist() if not i.is_dir()]
        elif b[:2]==b'\x1f\x8b': scan(name+'!gz',gzip.decompress(b),out,depth+1)
        elif b[257:262]==b'ustar':
            for m in tarfile.open(fileobj=io.BytesIO(b)):
                hits(m.name.encode(),m.name[-90:]+' [NAME]',out)
                if m.isfile(): scan(name+'!'+m.name,tarfile.open(fileobj=io.BytesIO(b)).extractfile(m.name).read(),out,depth+1)
        elif b[:4]==b'%PDF':
            import subprocess; r=subprocess.run(['/opt/homebrew/bin/python3','-c','import sys,pymupdf;d=pymupdf.open(stream=sys.stdin.buffer.read());print(d.metadata);[print(p.get_text()) for p in d]'],input=b,capture_output=True)
            if r.returncode: raise ValueError('PDF text')
            hits(r.stdout,name[-90:]+' [PDF text]',out)
    except Exception as e: out.append((name[-90:],'COULD NOT OPEN: '+type(e).__name__,1))
def files(ps):
    for p in ps:
        if os.path.isdir(p):
            for d,_,fs in os.walk(p):
                for f in fs: yield os.path.join(d,f),os.path.relpath(os.path.join(d,f),p)
        else: yield p,os.path.basename(p)
def check(ps):
    out=[];n=0
    for full,shown in files(ps): n+=1; scan(shown,open(full,'rb').read(),out)
    return n,out
if __name__=='__main__':
    if not IDS: sys.exit('REFUSED: could not read our own account number, so the scan cannot look for it')
    n,o=check(sys.argv[1:]); [print('  HIT',w,'|',k,'x',c) for w,k,c in o[:60]]; print(f'{n} files read, {len(o)} hits'); sys.exit(1 if o or not n else 0)
