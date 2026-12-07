import json,os,sys
R='~/forge/rank_index/public/nj_college/'
ids=json.load(open(R+'scripts/unitids.json'))
ip=json.load(open(R+'ipeds/ipeds_summary.json'))
sc=json.load(open(R+'scorecard/scorecard_extract.json'))
names={r['UNITID']:r['INSTNM'] for r in sc.values()}
D='2026-11-10'
U='https://educationdata.urban.org/api/v1/college-university/ipeds/'
SCURL='https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Institution_11022026.zip'
SCF='Most-Recent-Cohorts-Institution.csv (nj_college/scorecard/extracted/)'
def f(v,yr,url,item,file=None): return dict(value=v,year_or_cohort=yr,source_url=url,file=file,item=item+('; rows filtered to this unitid' if 'fips=34' in url else ''),date_read=D)
def num(x):
    try: return float(x)
    except: return None
out={}
for s,uid in ids.items():
    i=ip[s]; c=sc[s]; q='?fips=34'
    e=dict(college=names[str(uid)],ipeds_unitid=uid,
           unitid_source=f(uid,'IPEDS directory 2023',U+'directory/2023/?fips=34','unitid, inst_name exact match (NJ, fips=34)','ipeds/directory/directory_2023_fips34.json'))
    ipd={}
    for y in (2024,2023):
        ipd[f'ug_enrollment_fall{y}']=f(i.get(f'ef_ug_total_fall{y}'),f'Fall {y}',U+f'fall-enrollment/{y}/undergraduate/race/sex/?fips=34&sex=99&race=99','enrollment_fall where ftpt=99, degree_seeking=99, class_level=99 (total undergraduates)',f'ipeds/raw/fall-enrollment_{y}_ug_total.json')
        a=i.get(f'adm_fall{y}')
        if a and a['applied']>0:
            a=dict(a,acceptance_pct_1dp=round(100*a['admitted']/a['applied'],1),acceptance_pct_whole=int(100*a['admitted']/a['applied']+0.5))
        ipd[f'admissions_fall{y}']=f(a,f'Fall {y}',U+f'admissions-enrollment/{y}/{q}','number_applied/number_admitted/number_enrolled_total, sex=99 (first-time degree-seeking)',f'ipeds/raw/admissions-enrollment_{y}.json')
        r=i.get(f'ret_ft_fall{y}')
        ipd[f'retention_ft_fall{y}']=f(r,f'Fall {y-1} cohort returning Fall {y}',U+f'fall-retention/{y}/{q}','retention_rate, ftpt=1 (full-time)',f'ipeds/raw/fall-retention_{y}.json')
    ipd['student_faculty_ratio_fall2024']=f(i.get('sfr_2024'),'Fall 2024',U+f'student-faculty-ratio/2024/{q}','student_faculty_ratio',f'ipeds/raw/student-faculty-ratio_2024.json')
    for y in (2023,2022):
        g=i.get(f'gr_urbanyear{y}')
        if g: g={k:v for k,v in g.items() if k not in ('completers_100pct','rate_100pct_calc')}
        ipd[f'grad_rate_150pct_cohort{g["cohort_year"] if g else "?"}']=f(g,f'Fall {g["cohort_year"]} cohort' if g else None,U+f'grad-rates/{y}/{q}&race=99&sex=99&subcohort=2','completion_rate_150pct (6-yr), subcohort=2 bachelor\'s, race=99, sex=99; completers_100pct (4-yr) not published in this endpoint (-1)',f'ipeds/raw/grad-rates_{y}.json')
        p=(i.get(f'pell_gr_urbanyear{y}') or {}).get('2')
        if p and p['cohort_adj']==0: p=dict(p,note='Pell sub-cohort reported as 0 students; rate -1 (missing/not applicable)')
        ipd[f'pell_grad_rate_150pct_cohort{p["cohort_year"] if p else "?"}']=f(p,f'Fall {p["cohort_year"]} cohort' if p else None,U+f'grad-rates-pell/{y}/{q}','completion_rate_150pct, fed_aid_type=1 (Pell), subcohort=2',f'ipeds/raw/grad-rates-pell_{y}.json')
    e['ipeds']=ipd
    sco={}
    m={'UGDS':'degree-seeking undergraduate enrollment','ADM_RATE':'admission rate','SATVR25':'SAT EBRW 25th','SATVR75':'SAT EBRW 75th','SATMT25':'SAT math 25th','SATMT75':'SAT math 75th','ACTCM25':'ACT composite 25th','ACTCM75':'ACT composite 75th','RET_FT4':'first-time full-time retention','C100_4':'completion within 4 years (100% time), first-time full-time','D100_4':'cohort size for C100_4','C150_4':'completion within 6 years (150%)','D150_4':'cohort size for C150_4','C150_4_PELL':'Pell recipients completion within 150%','D150_4_PELL':'Pell cohort size','PCTPELL':'share of undergraduates receiving Pell'}
    for k,lab in m.items():
        sco[k]=f(c.get(k),'Scorecard Most Recent Cohorts release 2 Nov 2026 (year per Scorecard data dictionary)',SCURL,f'{k}: {lab}',SCF)
    e['scorecard']=sco
    p=R+f'cds/{s}/cds_extract.json'
    e['cds']=json.load(open(p)) if os.path.exists(p) else {'missing':'no extract written'}
    out[s]=e
json.dump(out,open(R+'nj_college_public.json','w'),indent=1)
print('wrote',len(out))
