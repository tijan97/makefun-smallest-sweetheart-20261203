import json,os,re
W=re.compile(r'[^\W_]+')
N=lambda w:w[0].isupper() and w!='I'
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
f=[x for x in os.listdir('/input') if x.endswith('.in')][0]
d=json.load(open('/input/'+f))
n,m,h,s=d['name'],d['mood'],d['history'],d['message']
ms={w.lower() for w in W.findall(s) if len(w)>2}
rec=[]
for t in h:
 if t.startswith('user: '):
  u=W.findall(t[6:])
  if ms&{w.lower() for w in u}:
   for w in u:
    if N(w) and w not in rec:rec.append(w)
rem=list(dict.fromkeys(w for w in W.findall(s) if N(w)))
r=f"Oh {n}, {M[m]}!"
if rec:r+=f" I remember {', '.join(rec)}."
c=[t[11:] for t in h if t.startswith('companion: ')]
if c and [w.lower() for w in W.findall(r)]==[w.lower() for w in W.findall(c[-1])]:r+=' again.'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':['mentioned '+w for w in rem]})+'\n')
