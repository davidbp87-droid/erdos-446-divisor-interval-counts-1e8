
import csv,subprocess
rows=list(csv.DictReader(open('table.csv')))
# independent: direct divisor enumeration per m, small X, compare with solver at same X
X=200000
out=subprocess.check_output(['./solver',str(X)],text=True).strip().splitlines()[1:]
solver={int(l.split(',')[0]):l.split(',') for l in out}
for n in [10,100,1000]:
 cge=c1=0
 for m in range(1,X+1):
  c=sum(1 for d in range(n+1,2*n) if m%d==0)
  if c>=1:cge+=1
  if c==1:c1+=1
 assert cge==int(solver[n][2]) and c1==int(solver[n][4]),(n,cge,c1,solver[n])
for r in rows:
 assert abs(float(r['ratio_ge1'])-int(r['count_ge1'])/int(r['X']))<1e-8
 assert int(r['count_exactly1'])<=int(r['count_ge1'])
print('verify446 OK: direct divisor enumeration X=200000 n=10,100,1000; ratios consistent; tamper would break ratio check')
