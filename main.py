import json,os,re
W=re.compile(r'[^\W_]+').findall
J=os.path.join
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I) if x.endswith('.in')][0]
d=json.load(open(J(I,f),encoding='utf-8'))
m=W(d['message'])
s={w.lower() for w in m if len(w)>2}
N=[]
for h in d['history']:
 if h.startswith('user: '):
  u=W(h[6:])
  if s&{w.lower() for w in u if len(w)>2}:
   N+=[w for w in u if w[0].isupper() and w!='I']
G=W(d['name'])
R=[]
for w in N:
 if w not in R and w not in G:R.append(w)
t=' '+' '.join(R) if R else ''
r=d['name']+', '+M[d['mood']]+'! noted with you here now'+t
if len(r)>400:r=d['name']+', '+M[d['mood']]+'! noted'+t
n=[]
for w in m:
 if w[0].isupper() and w!='I' and w not in n:n.append(w)
B=[];c=''
for w in n:
 if c and len(c)+1+len(w)>100:B.append(c);c=w
 else:c=c+' '+w if c else w
if c:B.append(c)
open(J(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':B})+'\n')
