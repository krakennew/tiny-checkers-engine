import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
def post(p,b):
 q=u.Request(E+p,json.dumps(b).encode(),{'content-type':'application/json'})
 for _ in range(3):
  try:
   with u.urlopen(q) as r:return json.load(r)
  except Exception:pass
 return None
G=[(-1,-1),(1,-1),(-1,1),(1,1)]
f=lambda i:2*(i&3)+(i>>2&1)
Q=['abcdefgh'[f(i)]+str(i//4+1) for i in range(32)]
def nb(i,d):
 x=f(i)+G[d][0];y=i//4+G[d][1]
 return y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1
H=[[nb(i,d) for d in range(4)] for i in range(32)]
L={'.':0,'b':1,'B':2,'w':3,'W':4}
M=[b+67 for b in b"'--''--'-33-39939??9?EE?MSSMKQQK"]
K=[b+142 for b in b'!++!!++!%//%%//%%//%%//%!++!!++!']
V=[[0]*32,M,K,0,0];V[3]=[-x for x in M[::-1]];V[4]=[-x for x in K[::-1]]
DS=[0,(2,3),range(4),(0,1),range(4)]
def jmp(b,i,p,pa,ca,cv,o):
 for d in DS[p]:
  j=H[i][d]
  if j<0:continue
  x=b[j]
  if not x or x//3==p//3:continue
  t=H[j][d]
  if t<0 or b[t]:continue
  b[i]=0;b[j]=0;b[t]=p;pa.append(t);ca.append((j,x));w=cv+(100 if x&1 else 175)
  if p&1 and(t>=28 if p==1 else t<4):
   b[t]=p+1;o.append((tuple(pa),tuple(ca),1,w,pa[0]*32+pa[1]))
  else:
   n=len(o);jmp(b,t,p,pa,ca,w,o)
   if len(o)==n:o.append((tuple(pa),tuple(ca),0,w,pa[0]*32+pa[1]))
  pa.pop();ca.pop();b[t]=0;b[j]=x;b[i]=p
def gen(b,s):
 o=[];w=[]
 for i,p in enumerate(b):
  if not p or p//3!=s:continue
  jmp(b,i,p,[i],[],0,o)
  if not o:
   for d in DS[p]:
    j=H[i][d]
    if j>=0 and not b[j]:
     w.append(((i,j),(),1 if p&1 and(j>=28 if p==1 else j<4) else 0,0,i*32+j))
 return (o,1) if o else (w,0)
def do(b,m):
 pa,ca,cr,cv,ky=m;p=b[pa[0]];t=pa[-1];n=p+1 if cr else p;w=V[n][t]-V[p][pa[0]]
 for j,x in ca:w-=V[x][j];b[j]=0
 b[pa[0]]=0;b[t]=n
 return w
def un(b,m):
 pa,ca,cr,cv,ky=m;p=b[pa[-1]];b[pa[-1]]=0;b[pa[0]]=p-1 if cr else p
 for j,x in ca:b[j]=x
TT={};NN=0;BG=30000;HI=[0]*1024;KI=[0]*24
class AB(Exception):pass
def qs(b,s,a,be,sc,q,np,qd,o,c):
 global NN
 NN+=1
 if NN>BG:raise AB
 v=sc if s==0 else -sc
 if np<=10:v+=v//3
 if v>=be:return be
 if v>a:a=v
 if not o:return -9999
 if not c or qd>8:return a
 o.sort(key=lambda m:-m[3])
 for m in o:
  w=do(b,m);o2,c2=gen(b,1-s);v=-qs(b,1-s,-be,-a,sc+w,0,np-len(m[1]),qd+1,o2,c2);un(b,m)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be,sc,q,np):
 global NN
 NN+=1
 if NN>BG:raise AB
 if q>=40:return 0
 o,c=gen(b,s)
 if not o:return -9999-d
 if d<=0:return qs(b,s,a,be,sc,q,np,0,o,c)
 z=(bytes(b),s);e=TT.get(z);ao=a;tm=-1
 if e and e[0]>=d:
  tm=e[3]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 o.sort(key=lambda m:-(100000*(m[4]==tm)+m[3]*10+m[2]*50+(500 if m[4]==KI[d] else 0)+HI[m[4]]))
 best=-99999;fl=2;bt=-1
 for m in o:
  w=do(b,m);v=-sr(b,1-s,d-1,-be,-a,sc+w,q+1 if not m[1] else 0,np-len(m[1]));un(b,m)
  if v>best:best=v;bt=m[4]
  if best>a:a=best
  if a>=be:
   fl=1
   if not m[1]:HI[m[4]]+=d*d;KI[d]=m[4]
   break
 if len(TT)>200000:TT.clear()
 TT[z]=(d,best,0 if fl==2 and best>ao else fl,bt)
 return best
def think(pos,legal):
 w=pos.split();b=bytearray(map(L.get,w[0]));s=0 if w[1]=='b' else 1;q=int(w[2])
 if len(legal)==1:return legal[0]
 o,c=gen(b,s);R={''.join(Q[x] for x in m[0]):m for m in o}
 legal.sort(key=lambda v:(-R[v][3],-R[v][2]))
 sc=0;np=0
 for i,p in enumerate(b):
  if p:sc+=V[p][i];np+=1
 best=legal[0];global NN;NN=0
 for d in range(1,21):
  try:
   cur=None;cv=-99999;a=-99999
   for mv in legal:
    m=R[mv];w=do(b,m);v=-sr(b,1-s,d-1,-99999,-a,sc+w,q+1 if not m[1] else 0,np-len(m[1]));un(b,m)
    if v>cv:cv=v;cur=mv
    if v>a:a=v
   best=cur;legal.remove(best);legal.insert(0,best)
  except AB:break
 return best
while True:
 g=post('/game',{})
 if not g or g.get('status')=='done':break
 while g.get('status')=='your_move':
  mv=think(g['position'],g['legal_moves'])
  h=post('/move',{'game':g['game'],'move':mv})
  if not h:
   h=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if not h:break
  g=h
if g:print('done',g['wins'],g['draws'],g['losses'],file=sys.stderr)
