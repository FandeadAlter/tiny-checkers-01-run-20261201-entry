import json,os,sys,urllib.request as U
E=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL is not set')
def P(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 return json.load(U.urlopen(q))
F=[(i%4)*2+(i//4)%2 for i in range(32)]
R=[i//4 for i in range(32)]
J=[[] for _ in range(32)];S=[[] for _ in range(32)]
for i in range(32):
 for a,c in((1,1),(1,-1),(-1,1),(-1,-1)):
  f=F[i]+a;r=R[i]+c
  if 0<=f<8 and 0<=r<8:
   j=r*4+(f-r%2)//2;S[i].append(j)
   f+=a;r+=c
   if 0<=f<8 and 0<=r<8:J[i].append((j,r*4+(f-r%2)//2))
PM=[R[i]*7+3-abs(F[i]-3) for i in range(32)]
PK=[max(0,5-abs(F[i]-3)-abs(R[i]-3))*3 for i in range(32)]
TT={};N=[0];LIM=15000
class X(Exception):pass
def V(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]
  elif p==2:t+=175+PK[i]
  elif p==3:t-=100+PM[31-i]
  elif p==4:t-=175+PK[31-i]
 return t
def A(b,m):
 c=bytearray(b);p=c[m[0][0]];c[m[0][0]]=0
 for j in m[1]:c[j]=0
 k=m[0][-1];c[k]=p
 if p==1 and R[k]==7:c[k]=2
 elif p==3 and R[k]==0:c[k]=4
 return bytes(c)
def Jm(b,s):
 me=(1,2) if s==0 else (3,4);fo=(3,4) if s==0 else (1,2);fw=1 if s==0 else -1;fr=7 if s==0 else 0
 out=[]
 def Jp(c,i,path,caps):
  p=c[i];kg=p in(2,4);n=len(out)
  for j,k in J[i]:
   if c[j] in fo and c[k]==0 and(kg or R[k]-R[i]==2*fw):
    d=bytearray(c);d[k]=d[i];d[i]=0;d[j]=0
    if p in(1,3) and R[k]==fr:
     d[k]=2 if s==0 else 4;out.append((path+(k,),caps+(j,)));continue
    Jp(bytes(d),k,path+(k,),caps+(j,))
  if len(out)==n and len(path)>1:out.append((path,caps))
 for i,p in enumerate(b):
  if p in me:
   kg=p in(2,4)
   for j,k in J[i]:
    if b[j] in fo and b[k]==0 and(kg or R[k]-R[i]==2*fw):Jp(b,i,(i,),());break
 return out
def G(b,s):
 out=Jm(b,s)
 if out:return out
 me=(1,2) if s==0 else (3,4);fw=1 if s==0 else -1
 for i,p in enumerate(b):
  if p in me:
   kg=p in(2,4)
   for k in S[i]:
    if b[k]==0 and(kg or R[k]-R[i]==fw):out.append(((i,k),()))
 return out
def Q(b,s,a,be):
 N[0]+=1
 if N[0]>LIM:raise X
 v=V(b) if s==0 else -V(b)
 if v>=be:return v
 if v>a:a=v
 for m in Jm(b,s):
  v=max(v,-Q(A(b,m),1-s,-be,-a))
  if v>=be:return v
  if v>a:a=v
 return v
def Sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise X
 k=(b,s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 m=G(b,s)
 if not m:return -9999+pl
 if d==0:return Q(b,s,a,be)
 ao=a;bo=be;best=-10**9
 def os(mv):
  v=10000 if mv==bm else 0
  for j in mv[1]:v+=100 if b[j] in(1,3) else 175
  if b[mv[0][0]] in(1,3) and R[mv[0][-1]]==(7 if s==0 else 0):v+=60
  return -v
 for mv in sorted(m,key=os):
  v=-Sr(A(b,mv),1-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=mv
  if v>a:a=v
  if a>=be:break
 TT[k]=(d,best,0 if ao<best<bo else 1 if best>=bo else 2,bm)
 return best
def best(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 r=m[0]
 for d in range(1,10):
  N[0]=0
  try:
   bb=None;bv=-10**9
   for mv in m:
    v=-Sr(A(b,mv),1-s,d-1,-10**9,10**9,1)
    if v>bv:bv=v;bb=mv
   r=bb
  except X:break
 if len(TT)>300000:TT.clear()
 return r
def sq(i):return chr(97+F[i])+str(R[i]+1)
def main():
 while True:
  g=P('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   pos=g['position'];b=bytes((0,1,2,3,4)['.bBwW'.index(c)] for c in pos.split()[0])
   s=0 if g['colour']=='black' else 1
   mv=best(b,s);ms=''.join(sq(i) for i in mv[0])
   if ms not in g['legal_moves']:
    print('WARN move not legal:',ms,g['legal_moves'],file=sys.stderr);ms=g['legal_moves'][0]
   g=P('/move',{'game':g['game'],'move':ms})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=='__main__':main()
