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
    def gate(self,F,add=True):
        h=tempfile.mkdtemp(prefix='org_gate_'); L=h+'/forge/ledger'; I=h+'/forge/public_mirror/indahl.ai'; O=h+'/forge/public_mirror/heuremen.org'
        for d in (L,I,O): os.makedirs(d)
        put(L,{'private_names.txt':'Zebulon Quux\n','private_scan_words.txt':'x\n1 Example Lane\n'})
        for d in (I,O): git(d,'init','-q'); put(d,{'a.txt':'x'}); git(d,'add','-A'); git(d,'commit','-qm','x')
        put(O,F)
        if add: git(O,'add','-A')
        return subprocess.run([sys.executable,os.path.join(HERE,'public_privacy_gate.py')],env={**os.environ,'HOME':h},capture_output=True,text=True)
    def test_clean_copies_pass(self): self.assertEqual(self.gate({'runs/a.py':'a=1\n'}).returncode,0)
    def test_a_private_name_in_the_heuremen_org_copy_is_refused(self): self.assertEqual(self.gate({'runs/a.py':'# Zebulon Quux\n'}).returncode,1)
    def test_a_file_new_in_this_push_is_read(self): self.assertEqual(self.gate({'runs/a.py':'# Zebulon Quux\n'},add=False).returncode,1)
    def test_a_text_file_is_read(self): self.assertEqual(self.gate({'runs/a.text':'1 Example Lane\n'}).returncode,1)
    def test_a_key_is_refused_and_not_printed(self):
        k='AKIA'+'ABCDEFGHIJKLMNOP'; r=self.gate({'runs/a.json':'{"k":"%s"}'%k}); self.assertEqual(r.returncode,1); self.assertNotIn(k,r.stdout+r.stderr)
if __name__=='__main__': unittest.main()
