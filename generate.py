
import csv,json
rows=list(csv.DictReader(open('table.csv')))
res=dict(rows=[dict(n=int(r['n']),X=int(r['X']),count_ge1=int(r['count_ge1']),
 ratio_ge1=float(r['ratio_ge1']),count_exactly1=int(r['count_exactly1']),
 ratio_exactly1=float(r['ratio_exactly1'])) for r in rows])
json.dump(res,open('results.json','w'),indent=1);print(res)
