import json
d=json.load(open('~/forge/rank_index/public/college/college_public.json'))
def g(x,*k):
    for kk in k:
        if not isinstance(x,dict): return None
        x=x.get(kk)
    return x
print('slug|unitid|CDS yr|B1|C1 acc% (whole)|SAT|ACT|I2|<20%|4yr/6yr (cohort)|B22|IPEDS UG F24|IPEDS 6yr c2018|IPEDS ret F24|SC PCTPELL|SC C150 Pell|IPEDS Pell 6yr c2018')
for s,e in d.items():
    for y in ('2025-2026','2024-2025'):
        c=g(e,'cds','years',y) or {}
        if not c.get('C1') and not c.get('B1_total_undergrad'):
            row=[s,str(e['ipeds_unitid']),y,'—' if c.get('exists') is False else 'none/blocked']+['']*7
        else:
            C1=c.get('C1') or {}; C9=c.get('C9') or {}; I3=c.get('I3') or {}; B=c.get('B_grad') or {}
            row=[s,str(e['ipeds_unitid']),y,str(g(c,'B1_total_undergrad','value')),f"{C1.get('acceptance_pct_1dp')} ({C1.get('acceptance_pct_whole')})",f"{C9.get('SAT_comp_25')}-{C9.get('SAT_comp_75')}",f"{C9.get('ACT_comp_25')}-{C9.get('ACT_comp_75')}",str(c.get('I2_ratio'))[:12],str(I3.get('pct_under_20_1dp')),f"{B.get('rate_4yr_1dp')}/{B.get('B10_6yr_rate_printed')} ({B.get('cohort')})",str(g(c,'B22_retention','value'))]
        if y=='2025-2026':
            ip=e['ipeds']; sc=e['scorecard']
            p=[v for k,v in ip.items() if k.startswith('pell_grad_rate_150pct_cohort2018')]
            gr=[v for k,v in ip.items() if k.startswith('grad_rate_150pct_cohort2018')]
            row+= [str(ip['ug_enrollment_fall2024']['value']), str(g(gr[0],'value','rate_150pct')) if gr else '', str(g(ip,'retention_ft_fall2024','value','rate')), sc['PCTPELL']['value'], sc['C150_4_PELL']['value'], str(g(p[0],'value','rate_150pct')) if p else '']
        print('|'.join(row))
