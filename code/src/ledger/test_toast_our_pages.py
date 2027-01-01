"""The public copy of heuremen.org keeps our own science pages with their citations. 31 December 2026: the findings page and StarQ had been missing from it since the 30th,
because one funder rule of ours took out any file naming a paper on its list. A paper an author asked us to take out still takes the page out, here as everywhere."""
import json,os,sys,tempfile,unittest
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import toast as T
FUNDER='2504.11111'; BANNED='2403.22222'; ASKED='10.1000/asked.1'; OURS='2101.33333'; BARE='2102.44444'; INDEX='2301.55555'
class Mirror(unittest.TestCase):
    def setUp(self):
        self.h=tempfile.mkdtemp(prefix='toast_'); w=self.w
        w('indahl-ai/removed_by_author.json',json.dumps([{'id':ASKED,'note':"removed at the author's request"},{'id':OURS,'by':'Heuremen LLC','note':'removed by Heuremen, 19 Nov 2026'},{'id':BARE},
            {'id':FUNDER,'note':"military line: banned 19 Dec 2026 by the owner's rule"}]))
        w('qia_leads/BANNED_IDS.txt','# funders\n'+BANNED+'\n'); w('frozen.json',json.dumps([INDEX])); self.old=(T.ROOT,T.REMOVED,T.FROZEN); T.ROOT=self.h; T.REMOVED=self.h+'/indahl-ai/removed_by_author.json'; T.FROZEN=self.h+'/frozen.json'
    def tearDown(self): T.ROOT,T.REMOVED,T.FROZEN=self.old
    def w(self,p,s): os.makedirs(os.path.dirname(self.h+'/'+p) or self.h,exist_ok=True); open(self.h+'/'+p,'w',encoding='utf8').write(s)
    def gone(self,repo,files,delete=False):
        for p,s in files.items(): self.w('public_mirror/%s/%s'%(repo,p),s)
        return sorted(T.purge_tree(self.h+'/public_mirror/'+repo,delete=delete,log=lambda *a:None))
    OUR=('findings.html','starq/index.html','runs/1.51/README.md.text')
    def test_our_pages_keep_a_paper_held_back_by_our_funder_rule(self): self.assertEqual(self.gone('heuremen.org',{p:'see arXiv:%s and arXiv:%s'%(FUNDER,BANNED) for p in self.OUR}),[])
    def test_our_pages_keep_a_paper_our_index_lists(self): self.assertEqual(self.gone('heuremen.org',{p:'see arXiv:'+INDEX for p in self.OUR}),[])
    def test_an_authors_request_takes_our_page_out(self): self.assertEqual(self.gone('heuremen.org',{p:'see doi.org/'+ASKED for p in self.OUR}),sorted(self.OUR))
    def test_it_is_really_deleted(self): self.gone('heuremen.org',{'findings.html':'see doi.org/'+ASKED,'starq/index.html':'arXiv:'+BANNED},delete=True); self.assertEqual([os.path.exists(self.h+'/public_mirror/heuremen.org/'+p) for p in self.OUR[:2]],[False,True])
    def test_any_entry_without_the_funder_reason_counts_as_a_request(self):
        for x in (OURS,BARE): self.assertEqual(self.gone('heuremen.org',{'findings.html':'arXiv:'+x}),['findings.html'],x)
    def test_an_entry_with_both_reasons_counts_as_a_request(self):
        self.w('indahl-ai/removed_by_author.json',json.dumps([{'id':FUNDER,'note':'military line'},{'id':FUNDER,'note':'author asked by reply'}])); self.assertEqual(self.gone('heuremen.org',{'findings.html':'arXiv:'+FUNDER}),['findings.html'])
        self.w('indahl-ai/removed_by_author.json',json.dumps([{'id':FUNDER,'note':'military line; the author asked too'}])); self.assertEqual(self.gone('heuremen.org',{'findings.html':'arXiv:'+FUNDER}),['findings.html'])
    def test_other_pages_of_heuremen_org_keep_the_old_rule(self): self.assertEqual(self.gone('heuremen.org',{'about.html':'arXiv:'+BANNED,'myfindings.html':'arXiv:'+BANNED}),['about.html','myfindings.html'])
    def test_indahl_ai_keeps_the_old_rule(self): self.assertEqual(self.gone('indahl.ai',{'findings.html':'arXiv:'+BANNED,'runs/1/a.text':'arXiv:'+FUNDER,'starq/index.html':'arXiv:'+INDEX}),['findings.html','runs/1/a.text','starq/index.html'])
    def test_the_lists_themselves_never_go_up(self): self.assertEqual(self.gone('heuremen.org',{'runs/removed_by_author.json':'[]'}),['runs/removed_by_author.json'])
    def test_inside_a_zip(self):
        import zipfile
        for x,want in ((BANNED,[]),(ASKED,['runs/a.zip'])):
            os.makedirs(self.h+'/public_mirror/heuremen.org/runs',exist_ok=True)
            with zipfile.ZipFile(self.h+'/public_mirror/heuremen.org/runs/a.zip','w') as z: z.writestr('a.txt','see '+x)
            self.assertEqual(self.gone('heuremen.org',{}),want)
if __name__=='__main__': unittest.main()
