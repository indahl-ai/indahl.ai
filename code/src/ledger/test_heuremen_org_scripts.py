"""The public copy of heuremen.org carries the site's own scripts. 31 December 2026: 878 of 1,085 were missing, because the copy skips *.py and nothing put them back,
and the name and address gate never read this copy at all."""
import os,re,subprocess,sys,tempfile,unittest
HERE=os.path.dirname(os.path.abspath(__file__)); STEP=os.path.join(HERE,'heuremen_org_scripts.py')
git=lambda d,*a:subprocess.run(['git','-C',d,'-c','user.name=t','-c','user.email=t@example.com',*a],capture_output=True,text=True,check=True)
def put(d,F):
    for k,v in F.items(): p=os.path.join(d,k); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(v)
def copy(site,there=None,loose=None):
    h=tempfile.mkdtemp(prefix='org_scripts_'); s,m=h+'/site',h+'/copy'
    for d in (s,m): os.makedirs(d); git(d,'init','-q')
    put(s,{'index.html':'x',**site}); git(s,'add','-A'); git(s,'commit','-qm','x'); put(s,loose or {}); put(m,{'index.html':'x',**(there or {})})
    r=subprocess.run([sys.executable,STEP,s,m],capture_output=True,text=True); f={os.path.relpath(os.path.join(a,n),m):open(os.path.join(a,n)).read() for a,_,N in os.walk(m) if '.git' not in a.split(os.sep) for n in N}
    return r,f
class Scripts(unittest.TestCase):
    def test_a_missing_script_is_copied(self):
        r,f=copy({'runs/1.1/a.py':'a=1\n'}); self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(f.get('runs/1.1/a.py'),'a=1\n')
    def test_an_old_copy_is_brought_up_to_date(self):
        r,f=copy({'e/a.py':'a=2\n'},{'e/a.py':'a=1\n'}); self.assertEqual(f['e/a.py'],'a=2\n')
    def test_a_script_with_a_home_folder_path_is_held_and_named(self):
        r,f=copy({'e/a.py':"p='/Users/someone/x'\n",'e/b.py':'b=1\n'}); self.assertNotIn('e/a.py',f); self.assertIn('e/b.py',f); self.assertIn('e/a.py',r.stdout); self.assertEqual(r.returncode,0)
    def test_a_script_with_a_session_folder_path_is_held_and_named(self):
        r,f=copy({'e/a.py':"p='/private/tmp/x'\n"}); self.assertNotIn('e/a.py',f); self.assertIn('e/a.py',r.stdout)
    def test_a_held_script_leaves_the_copy_that_is_there_alone(self):
        r,f=copy({'e/a.py':"p='/Users/someone/new'\n"},{'e/a.py':'old=1\n'}); self.assertEqual(f['e/a.py'],'old=1\n')
    def test_a_script_with_a_key_in_it_is_held_and_the_key_is_not_printed(self):
        k='AKIA'+'ABCDEFGHIJKLMNOP'; r,f=copy({'e/a.py':"k='%s'\n"%k}); self.assertNotIn('e/a.py',f); self.assertIn('e/a.py',r.stdout); self.assertNotIn(k,r.stdout+r.stderr)
    def test_a_script_the_site_does_not_track_is_not_copied(self):
        r,f=copy({'e/a.py':'a=1\n'},loose={'e/draft.py':'d=1\n'}); self.assertNotIn('e/draft.py',f)
    def test_what_goes_up_is_what_is_committed(self):   # a dry run puts unshipped text in the site folder for a few minutes
        r,f=copy({'e/a.py':'a=1\n'},loose={'e/a.py':'a=unshipped\n'}); self.assertEqual(f.get('e/a.py'),'a=1\n')
    def test_the_push_runs_the_step_after_the_copy_and_before_the_gates(self):
        t=open(os.path.join(HERE,'push_public.sh')).read(); a=t.index('$B/heuremen.org/ $M/heuremen.org/'); self.assertIn('heuremen_org_scripts.py',t); b=t.index('heuremen_org_scripts.py'); self.assertLess(a,b); self.assertLess(b,t.index("python3 - <<'PY'",a) if "python3 - <<'PY'" in t[a:] else len(t)); self.assertLess(b,t.index('public_privacy_gate.py'))
class Gate(unittest.TestCase):
    def gate(self,F,add=True,repo='heuremen.org'):
        h=tempfile.mkdtemp(prefix='org_gate_'); L=h+'/forge/ledger'; G={r:h+'/forge/public_mirror/'+r for r in('indahl.ai','heuremen.org')}; os.makedirs(L)
        for d in G.values(): os.makedirs(d)
        put(L,{'private_names.txt':'Zebulon Quux\n','private_scan_words.txt':'x\n1 Example Lane\n'})
        for d in G.values(): git(d,'init','-q'); put(d,{'a.txt':'x'}); git(d,'add','-A'); git(d,'commit','-qm','x')
        put(G[repo],F)
        if add: git(G[repo],'add','-A'); git(G[repo],'commit','-qm','y')
        r=subprocess.run([sys.executable,os.path.join(HERE,'public_privacy_gate.py')],env={**os.environ,'HOME':h},capture_output=True,text=True); H=L+'/public_held_new.tsv'; self.held=open(H).read() if os.path.exists(H) else ''; self.top=G; return r
    def test_clean_copies_pass(self): self.assertEqual(self.gate({'runs/a.py':'a=1\n'}).returncode,0); self.assertEqual(self.held,'')
    def test_a_private_name_in_a_file_already_public_stops_the_push(self):
        for r in('heuremen.org','indahl.ai'): self.assertEqual(self.gate({'runs/a.py':'# Zebulon Quux\n'},repo=r).returncode,1,r)
    def test_a_new_file_with_a_private_name_is_held_back_and_named(self):
        for r in('heuremen.org','indahl.ai'):
            x=self.gate({'runs/a.py':'# Zebulon Quux\n','runs/b.py':'b=1\n'},add=False,repo=r); self.assertEqual(x.returncode,0,r); self.assertIn(r+'\truns/a.py\tprivate name',self.held); self.assertNotIn('b.py',self.held); self.assertIn('runs/a.py',x.stdout); self.assertNotIn('Quux',self.held+x.stdout)
    def test_a_held_file_is_not_deleted(self): self.gate({'runs/a.py':'# Zebulon Quux\n'},add=False,repo='indahl.ai'); self.assertTrue(os.path.exists(self.top['indahl.ai']+'/runs/a.py'))
    def test_the_list_is_made_again_at_each_push(self): self.gate({'runs/a.py':'# Zebulon Quux\n'},add=False); self.assertTrue(self.held); self.gate({'runs/a.py':'a=1\n'},add=False); self.assertEqual(self.held,'')
    def test_a_text_file_is_read(self): self.assertEqual(self.gate({'runs/a.text':'1 Example Lane\n'}).returncode,1)
    def test_a_key_is_refused_and_not_printed(self):
        k='AKIA'+'ABCDEFGHIJKLMNOP'; r=self.gate({'runs/a.json':'{"k":"%s"}'%k}); self.assertEqual(r.returncode,1); self.assertNotIn(k,r.stdout+r.stderr)
    def test_a_new_file_with_a_key_is_held_back_on_indahl_ai(self):
        k='AKIA'+'ABCDEFGHIJKLMNOP'; r=self.gate({'a b/k.json':'{"k":"%s"}'%k},add=False,repo='indahl.ai'); self.assertIn('indahl.ai\ta b/k.json\ta key',self.held); self.assertNotIn(k,self.held+r.stdout+r.stderr)
class Commit(unittest.TestCase):
    def test_the_push_commits_everything_but_the_held_files(self):
        t=open(os.path.join(HERE,'push_public.sh')).read(); line=[l for l in t.split('\n') if l.startswith('hold_back()')]; self.assertEqual(len(line),1); h=tempfile.mkdtemp(prefix='org_hold_'); g=h+'/indahl.ai'; os.makedirs(g); git(g,'init','-q'); put(g,{'a.txt':'x'}); git(g,'add','-A'); git(g,'commit','-qm','x')
        put(g,{'a.txt':'y','n/new file.py':'n','n/held one.py':'h','n/other.py':'o'}); put(h,{'held.tsv':'indahl.ai\tn/held one.py\tprivate name\nheuremen.org\tn/other.py\tprivate name\n'})
        subprocess.run(['bash','-c',line[0]+'\ncd "%s" && git add -A && hold_back indahl.ai "%s/held.tsv"'%(g,h)],check=True); s=git(g,'diff','--cached','--name-only').stdout.split('\n'); self.assertEqual(sorted(x for x in s if x),['a.txt','n/new file.py','n/other.py']); self.assertTrue(os.path.exists(g+'/n/held one.py'))
    def test_the_push_uses_it_between_adding_and_committing(self):
        t=open(os.path.join(HERE,'push_public.sh')).read(); i=t.index('cd "$M/$r"; git add -A'); self.assertIn('hold_back "$r"',t[i:t.index('commit -q -m "Site and code update',i)])
class Alert(unittest.TestCase):
    def go(self,held):
        p=next(x for x in(os.path.join(HERE,'alerts_check.py'),os.path.join(HERE,'..','watch','alerts_check.py')) if os.path.exists(x)); t=open(p).read(); self.assertIn('# public:held',t); i=t.index('# public:held'); j=t.index('# end public:held',i); B=tempfile.mkdtemp(prefix='org_alert_'); os.makedirs(B+'/ledger'); F=[]
        if held is not None: open(B+'/ledger/public_held_new.tsv','w').write(held)
        exec(t[i:j],{'B':B,'flag':lambda k,w:F.append((k,w))}); return F
    def test_a_held_file_keeps_an_alert_open(self): F=self.go('indahl.ai\ta b/k.json\ta key\n'); self.assertEqual(F[0][0],'public:held'); self.assertIn('indahl.ai/a b/k.json',F[0][1])
    def test_nothing_held_means_no_alert(self): self.assertEqual(self.go(''),[]); self.assertEqual(self.go(None),[])
    def test_the_push_does_not_write_to_the_alerts_file_for_this(self): self.assertNotIn('[public:held]',open(os.path.join(HERE,'push_public.sh')).read())   # alerts_check.py rewrites that file, so a line added there erases itself
if __name__=='__main__': unittest.main()
