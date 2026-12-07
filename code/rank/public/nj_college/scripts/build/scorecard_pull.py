import csv,json,sys
ids=json.load(open('~/forge/rank_index/public/nj_college/scripts/unitids.json'))
want={str(v):k for k,v in ids.items()}
cols=['UNITID','INSTNM','UGDS','ADM_RATE','SATVR25','SATVR75','SATMT25','SATMT75','SAT_AVG','ACTCM25','ACTCM75','RET_FT4','C100_4','C150_4','C150_4_PELL','PCTPELL','C150_4_POOLED','D150_4','D100_4','D150_4_PELL','RET_FT4_POOLED']
r=csv.DictReader(open(sys.argv[1],encoding='utf-8-sig'))
missing=[c for c in cols if c not in r.fieldnames]; print('missing cols',missing)
out={}
for row in r:
    if row['UNITID'] in want:
        out[want[row['UNITID']]]={c:row.get(c) for c in cols if c in row}
json.dump(out,open(sys.argv[2],'w'),indent=1)
for k,v in out.items(): print(k,v)
