import json,os,sys,urllib.request,urllib.error
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
R=[i//4 for i in range(32)]
F=[(i%4)*2+i//4%2 for i in range(32)]
ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)];JM=[[-1]*32 for _ in range(32)]
for s in range(32):
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r=R[s]+a;f=F[s]+b
  if 0<=r<8 and 0<=f<8 and (r+f)%2==0:
   t=r*4+f//2;ST[s][d]=t;r+=a;f+=b
   if 0<=r<8 and 0<=f<8 and (r+f)%2==0:
    j=r*4+f//2;JU[s][d]=j;JM[s][j]=t
def D(p): return range(4) if p*p==4 else (0,1) if p>0 else (2,3)
def C(b,q,p,h,o):
 f=0
 for d in D(p):
  m=ST[q][d];j=JU[q][d]
  if j>=0 and not b[j] and b[m] and (b[m]>0)!=(p>0):
   f=1;v=b[m];b[m]=0;b[q]=0;b[j]=p
   if (p==1 and R[j]==7) or (p==-1 and R[j]==0): o.append(h+[j])
   else: C(b,j,p,h+[j],o)
   b[j]=0;b[m]=v;b[q]=p
 if not f and len(h)>1: o.append(h)
def G(b,s):
 o=[]
 for q,p in enumerate(b):
  if p and (p>0)==(s>0): C(b,q,p,[q],o)
 if o: return o
 for q,p in enumerate(b):
  if p and (p>0)==(s>0):
   for d in D(p):
    t=ST[q][d]
    if t>=0 and not b[t]: o.append([q,t])
 return o
def A(b,h):
 n=b[:];p=n[h[0]];n[h[0]]=0
 for a,c in zip(h,h[1:]): n[JM[a][c]]=0
 e=h[-1]
 if p==1 and R[e]==7: p=2
 if p==-1 and R[e]==0: p=-2
 n[e]=p;return n
def E(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p==1: t+=100+7*R[i]+(5 if not R[i] else 0);n+=1
  elif p==2: t+=250;n+=1
  elif p==-1: t-=100+7*(7-R[i])+(5 if R[i]==7 else 0);n+=1
  elif p: t-=250;n+=1
 return (t+t*(24-n)//40)*s
N=[0];B=25000;T={};H={}
class X(Exception): pass
def Q(b,s,a,e,p,n):
 N[0]+=1
 if N[0]>B: raise X
 if n>=40: return 0
 m=G(b,s)
 if not m: return -10000+p
 c=[x for x in m if abs(R[x[1]]-R[x[0]])==2]
 if not c: return E(b,s)
 for x in c:
  v=-Q(A(b,x),-s,-e,-a,p+1,0)
  if v>=e: return e
  if v>a: a=v
 return a
def S(b,s,d,a,e,p,n):
 N[0]+=1
 if N[0]>B: raise X
 if n>=40: return 0
 k=(tuple(b),s,d,n);y=T.get(k)
 if y:
  v,f,_=y
  if f==0: return v
  if f==1 and v>=e: return v
  if f==2 and v<=a: return v
 m=G(b,s)
 if not m: return -10000+p
 if not d: return Q(b,s,a,e,p,n)
 def K(x):
  if abs(R[x[1]]-R[x[0]])==2: return (0,-sum(100 if abs(b[JM[a][c]])==1 else 250 for a,c in zip(x,x[1:])),-len(x))
  return (1,-H.get((s,x[0],x[-1]),0))
 if y and y[2] in m: m=[y[2]]+[x for x in m if x!=y[2]]
 else: m.sort(key=K)
 o=a;w=-99999;bm=m[0]
 for x in m:
  v=-S(A(b,x),-s,d-1,-e,-a,p+1,0 if abs(R[x[1]]-R[x[0]])==2 else n+1)
  if v>w: w=v;bm=x
  if w>a: a=w
  if a>=e:
   H[(s,x[0],x[-1])]=H.get((s,x[0],x[-1]),0)+d*d
   break
 T[k]=(w,0 if w<=o else 1 if w>=e else 2,bm)
 return w
def Z(b,s,n):
 m=G(b,s)
 if len(m)==1: return m[0]
 if len(T)>150000: T.clear()
 N[0]=0;best=m[0]
 for d in range(1,11):
  try:
   w=-99999;a=-99999;bm=best
   o=[best]+[x for x in m if x!=best]
   for x in o:
    v=-S(A(b,x),-s,d-1,-99999,-a,1,0 if abs(R[x[1]]-R[x[0]])==2 else n+1)
    if v>w: w=v;bm=x
    if w>a: a=w
   best=bm
  except X: break
 return best
V={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def P(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 with urllib.request.urlopen(q) as r: return json.load(r)
def nm(s): return chr(97+F[s])+str(R[s]+1)
while True:
 g=P('/game',{})
 if g['status']=='done': break
 while g['status']=='your_move':
  q=g['position'].split();b=[V[c] for c in q[0]]
  s=1 if q[1]=='b' else -1
  h=Z(b,s,int(q[2]));mv=''.join(nm(x) for x in h)
  try: g=P('/move',{'game':g['game'],'move':mv})
  except urllib.error.HTTPError: g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
