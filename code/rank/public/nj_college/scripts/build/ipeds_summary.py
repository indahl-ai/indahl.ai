import json,sys
B='~/forge/rank_index/public/nj_college/ipeds/raw/'
ids=json.load(open('~/forge/rank_index/public/nj_college/scripts/unitids.json'))
inv={v:k for k,v in ids.items()}
def L(f): return [r for r in json.load(open(B+f))['results'] if r['unitid'] in inv]
out={k:{'unitid':v} for k,v in ids.items()}
for y in (2024,2023):
    for r in L(f'fall-enrollment_{y}_ug_total.json'):
        if r['ftpt']==99 and r['degree_seeking']==99 and r['class_level']==99:
            out[inv[r['unitid']]][f'ef_ug_total_fall{y}']=r['enrollment_fall']
    for r in L(f'admissions-enrollment_{y}.json'):
        if r['sex']==99:
            out[inv[r['unitid']]][f'adm_fall{y}']=dict(applied=r['number_applied'],admitted=r['number_admitted'],enrolled=r['number_enrolled_total'])
    for r in L(f'fall-retention_{y}.json'):
        if r['ftpt']==1:
            out[inv[r['unitid']]][f'ret_ft_fall{y}']=dict(rate=r['retention_rate'],returning=r['returning_students'],cohort_adj=r['prev_cohort_adj'])
for r in L('student-faculty-ratio_2024.json'):
    out[inv[r['unitid']]]['sfr_2024']=r['student_faculty_ratio']
for y in (2023,2022):
    for r in L(f'grad-rates_{y}.json'):
        if r['subcohort']==2 and r['race']==99 and r['sex']==99:
            c=r['cohort_adj_150pct']
            out[inv[r['unitid']]][f'gr_urbanyear{y}']=dict(cohort_year=r['cohort_year'],cohort_adj=c,completers_100pct=r['completers_100pct'],completers_150pct=r['completers_150pct'],rate_150pct=r['completion_rate_150pct'],rate_100pct_calc=(round(100*r['completers_100pct']/c,1) if c and c>0 and r['completers_100pct'] is not None and r['completers_100pct']>=0 else None))
    for r in L(f'grad-rates-pell_{y}.json'):
        if r['fed_aid_type']==1 and r['subcohort'] in (2,99):
            out[inv[r['unitid']]].setdefault(f'pell_gr_urbanyear{y}',{})[r['subcohort']]=dict(cohort_year=r['cohort_year'],cohort_adj=r['cohort_adj'],completers_150pct=r['completers_150pct'],rate_150pct=r['completion_rate_150pct'])
json.dump(out,open(sys.argv[1],'w'),indent=1)
for k,v in out.items():
    print(k,v.get('ef_ug_total_fall2024'),v.get('ef_ug_total_fall2023'),v.get('adm_fall2024'),v.get('ret_ft_fall2024'),v.get('sfr_2024'),v.get('gr_urbanyear2023'),v.get('pell_gr_urbanyear2023'))
