#!/usr/bin/env python3
"""starq_sync.py (30 Dec 2026): StarQ's words come from the live findings page, never typed twice.
The owner, 30 Dec
  python3 ledger/starq_sync.py           refill heuremen.org/starq and heuremen.com/starq from heuremen.org/findings.html (files only, no deploy)
  python3 ledger/starq_sync.py --check   exit 1 if either copy differs from the page (deploy_heuremen_org.sh runs this)"""
import re,json,html,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from finding_rows import rows as as_rows
B=os.path.expanduser('~/forge/'); PG=B+'heuremen.org/findings.html'; SQ=[B+'heuremen.org/starq/index.html',B+'cloudflare-workers/heuremen-home/public/starq/index.html']
pg=open(PG,encoding='utf8').read(); st=open(SQ[0],encoding='utf8').read(); J=json.JSONDecoder()
SUP=str.maketrans('0123456789−-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁻')
def T(s):
    s=re.sub(r'<sup>([^<]*)</sup>',lambda m:html.unescape(m[1]).translate(SUP),s)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
def block(name):
    i=st.index('window.%s='%name)+len(name)+8; v,e=J.raw_decode(st[i:]); return i,i+e,v
# findings
heads=[(m.start(),T(m[2]),T(m[3])) for m in re.finditer(r'<h2 id="([^"]+)">(\d+\. .*?)</h2><p class="say">(.*?)</p>',pg,re.S)]
assert len(heads)==8,len(heads)
F=[]; loose=[]
for m in re.finditer(r'<div class="f" id="f-([0-9a-f]+)"><div class="n">([\d.]+)</div><div><h3>(.*?)</h3>(.*?)</div></div>',pg,re.S):
    b=as_rows(m[4]); sh=re.search(r'<p class="shows">(.*?)</p>',b,re.S); so=re.search(r'<p class="src">(.*?)</p>',b,re.S)
    ev=''; was=''   # 31 Dec 2026: a table's rows are carried too, each on its own line. Anything else in a finding that is not carried is named at the end
    for r,x in re.findall(r'<p( data-row)?>(.*?)</p>',b,re.S): ev+=('\n' if r or was else ' ')*bool(ev)+T(x); was=r
    x=T(re.sub(r'<p(?: data-row| class="shows"| class="src")?>.*?</p>',' ',b,flags=re.S)); loose+=[m[2]+' "'+x[:90]+'"']*bool(x)
    src=T(so[1]); assert sh and so and ev,m[2]
    F.append(dict(id=m[1],n=m[2],section=[h[1] for h in heads if h[0]<m.start()][-1],claim=T(m[3]),evidence=ev,shows=T(sh[1]),source=src,links=re.findall(r'href="([^"]+)"',so[1]),ours=src.lower().find('our data')>=0))
assert len(F)==pg.count('<div class="f" id="f-') and len({f['id'] for f in F})==len(F)
# equation terms, in the page's order; keys are what the map prints on each box
KEY=[('charges × volts','QV'),('light in','hfᵢₙ'),('heat in','Hᵢₙ'),('mass lost','Δmc²'),('light out','hfₒᵤₜ'),('infrared','hfIR'),('sound','hfₛ'),('EMP','UB'),('neutrinos','Eνν̄'),('binding energy','Eb')]
rows=re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?) <a href="#(?:f-)?([0-9a-z]+)">(?:Finding|Math)</a></td></tr>',pg[pg.index('<div class="eq big">'):pg.index('The same exchange, step by step')],re.S)
assert len(rows)==10 and all(T(r[1]).startswith(k[0]) for r,k in zip(rows,KEY)),[T(r[1]) for r in rows]
clean=lambda s:re.sub(r'</?(?!sub|sup)[a-z][^>]*>','',s)
terms=[dict(key=k,symbol_html=clean(r[0]),number_html=clean(r[2]),symbol=y,what=T(r[1]),number=T(r[2]),fid=r[3]) for r,(k,y) in zip(rows,KEY)]
i1,j1,L=block('LAYERS2'); i2,j2,_=block('FINDINGS'); i3,j3,L1=block('LAYERS')
L['balance_line']=' + '.join(k for k,_ in KEY[:4])+' = '+' + '.join(k for k,_ in KEY[4:]); L['terms']=terms
cap=re.search(r'<p class="cap">(.*?)</p>',pg[pg.index('<div class="eq big">'):],re.S)[1]; L['equation_note']=[T(cap),'The pairs are our claim. The findings page counts them in its worked math.']
PARTS={'1':['EMP','q (light)'],'2':['F (time)'],'3':['charges × volts'],'4':['light in','heat in','infrared','sound','binding energy'],'5':['sound','EMP'],'6':['light out','mass lost','neutrinos'],'7':['light in','light out'],'8':['light out']}
L['sections']=[dict(section=h[1],says=h[2],count=sum(f['section']==h[1] for f in F),first=h[1][0],equation_parts=PARTS[h[1][0]]) for h in heads]
ip=pg[pg.index('<h2 id="int">'):]; ip=ip[:ip.index('<h2',5)] if '<h2' in ip[5:] else ip
P=[T(x) for x in re.findall(r'<p(?: class="src")?>(.*?)</p>',ip,re.S)]
# 31 Dec 2026: the whole section is carried. Each piece runs from its opening words to the next piece's, one paragraph to a line. What sits between Build and Split is the sixth piece. (Before, seven paragraphs were picked by name and a new one was skipped without a word.)
at=lambda s:[i for i,p in enumerate(P) if p.startswith(s)][0]
c=[at(s) for s in ('▲ Build.','▼ Split.','This is our interpretation','The standard account','Nothing we have run')]; assert c==sorted(c),c
J1='\n'.join; L['theory']=[P[c[0]]]+[J1(P[a:b]) for a,b in zip(c[1:],c[2:]+[len(P)])]+([J1(P[c[0]+1:c[1]])] if c[1]>c[0]+1 else [])
squash=lambda s:re.sub(r'\s+','',s); body=ip[ip.index('</h2>')+5:]; left=[T(x) for x in re.split(r'</(?:p|li|td|th|h[1-6]|div|figcaption)>',body)]; have=squash(''.join(L['theory']))
left=[x for x in left if x and squash(x) not in have]
note=' | note: StarQ does not carry '+str(len(left))+' piece(s) of the Interpretation section: '+'; '.join('"'+x[:90]+'"' for x in left) if left else ''
note+=' | note: StarQ does not carry some words of '+str(len(loose))+' finding(s): '+'; '.join(loose) if loose else ''
for lst in (L['old_layers'],L1['layers']):
    for o in lst:
        if o['id']=='SQ-4': o['name']='the light stays in its patch'; o['says']='One light turns seats all over its own patch of eight, and mostly not past it. More light close by could explain part of that. Which light and which seat decide who turns, and the one next door is the quiet one.'
L1['credit']='Heuremen LLC'  # the standing byline for pages (26 Dec)
d=lambda v:json.dumps(v,ensure_ascii=False).replace('</','<\\/')
out=st
for i,j,v in sorted([(i1,j1,L),(i2,j2,F),(i3,j3,L1)],reverse=True): out=out[:i]+d(v)+out[j:]
# drawing code: ten terms in two rows, five theory spots, the mass term's link. Each swap runs once and is skipped after.
for a,b in (("const tc=nar?4:8,","const tc=nar?4:5,"),
 ("{x:X0,y:L.testY,w:1400,word:'test'}]","{x:X0,y:L.testY,w:1700,word:'prediction'},{x:X0+1850,y:L.testY,w:1700,label:'the standard account'},{x:X0+3700,y:L.testY,w:1700,label:'the test that would tell them apart'}"),
 ("label:'the test that would tell them apart'}]","label:'the test that would tell them apart'},{x:-2600,y:OLD.pic?2100:-600,w:1300,word:'clockbonds'}]"),
 ("'+TL+'</b><br>'+esc(p);","'+TL+'</b><br>'+p.split('\\n').map(esc).join('<br><br>');"),
 ("const ls=wrapPx(p,bp,T.w*view.s,false);","const ls=p.split('\\n').flatMap((q,n)=>(n?['']:[]).concat(wrapPx(q,bp,T.w*view.s,false)));"),
 ("L.terms=BAL.map((b,i)=>({t:b.t,","L.terms=BAL.map((b,i)=>({t:(i&&i%tc===0?b.op+' ':'')+b.t,"),  # a sign at a row's start is written in the box, or a phone loses the equals sign
 ("const ph='<b>our interpretation: '+T.word+'</b>","const TL=T.label||'our interpretation: '+T.word;const ph='<b>'+TL+'</b>"),
 ("const lt='our interpretation: '+T.word;","const lt=TL;"),
 ("esc((LJ.link||'').replace('ID',tm.fid))+'\">Finding</a>'","esc((LJ.link||'').replace(tm.fid==='mass'?'f-ID':'ID',tm.fid))+'\">'+(tm.fid==='mass'?'Math':'Finding')+'</a>'")):
    if b not in out: assert out.count(a)==1,(out.count(a),a); out=out.replace(a,b)
a,b="'</b><br>'+esc(f.evidence)+'<br>'","'</b><br>'+f.evidence.split('\\n').map(esc).join('<br>')+'<br>'"   # the panel starts a new line at each table row; put in once a finding holds a table
if any('\n' in f['evidence'] for f in F) and b not in out: assert out.count(a)==1,(out.count(a),a); out=out.replace(a,b)
bad=[p for p in SQ if open(p,encoding='utf8').read()!=out]
if '--check' in sys.argv:
    print('starq matches the findings page'+note if not bad else 'STARQ DIFFERS FROM THE FINDINGS PAGE: run python3 ledger/starq_sync.py, look at it, deploy both ('+', '.join(bad)+')'); sys.exit(bool(bad))
for p in bad: open(p,'w',encoding='utf8').write(out)
print(len(F),'findings;',[s['count'] for s in L['sections']],'; wrote',len(bad),'file(s)'+note)
