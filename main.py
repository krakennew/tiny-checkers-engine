import json,os,sys,urllib.request
U=os.environ['MAKEFUN_ENV_URL']
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception:return None
D=[(-1,-1),(1,-1),(-1,1),(1,1)]
N=['abcdefgh'[2*(i&3)+(i>>2&1)]+str((i>>2)+1) for i in range(32)]
def nb(i,d):
 f=2*(i&3)+(i>>2&1);r=i>>2;f+=D[d][0];r+=D[d][1]
 return r*4+(f-(r&1))//2 if 0<=f<8 and 0<=r<8 else -1
NB=[[nb(i,d) for d in range(4)] for i in range(32)]
C={'.':0,'b':1,'B':2,'w':3,'W':4}
Y=bytearray
f=lambda i:2*(i&3)+(i>>2&1)
VM=[100+5*(i>>2)+(4 if 2<=f(i)<=5 else 0)+(5 if i<4 else 0) for i in range(32)]
VK=[130+(4 if 2<=f(i)<=5 else 0) for i in range(32)]
E=[[0]*32,VM,VK,0,0];E[3]=[-x for x in VM[::-1]];E[4]=[-x for x in VK[::-1]]
def J(b,i,p,pa,cp,o):
 for d in range(4):
  if p&1 and (p==1)!=(d>1):continue
  j=NB[i][d]
  if j<0:continue
  q=b[j]
  if not q or q//3==p//3:continue
  k=NB[j][d]
  if k<0 or b[k]:continue
  c=Y(b);c[i]=0;c[j]=0;c[k]=p;r=k>>2
  if p==1 and r==7:c[k]=2;o.append((c,pa+[k],cp+1,1));continue
  if p==3 and r==0:c[k]=4;o.append((c,pa+[k],cp+1,1));continue
  n=len(o);J(c,k,p,pa+[k],cp+1,o)
  if len(o)==n:o.append((c,pa+[k],cp+1,0))
def gen(b,s):
 o=[]
 for i,p in enumerate(b):
  if not p or p//3!=s:continue
  J(b,i,p,[i],0,o)
 if o:
  o.sort(key=lambda t:-t[2]);return o
 q=[]
 for i,p in enumerate(b):
  if not p or p//3!=s:continue
  for d in range(4):
   if p&1 and (p==1)!=(d>1):continue
   j=NB[i][d]
   if j>=0 and not b[j]:
    c=Y(b);c[i]=0;c[j]=p;r=j>>2;cr=0
    if p==1 and r==7:c[j]=2;cr=1
    if p==3 and r==0:c[j]=4;cr=1
    q.append((c,[i,j],0,cr))
 q.sort(key=lambda t:-t[3]);return q
def ev(b,s):
 t=0
 for i,p in enumerate(b):t+=E[p][i]
 return t if s==0 else -t
TT={};NN=0;BG=12000;H=[0]*1024;K=[(-1,-1)]*16
class AB(Exception):pass
def qs(b,s,a,be,qd):
 global NN
 NN+=1
 if NN>BG:raise AB
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 o=[]
 for i,p in enumerate(b):
  if not p or p//3!=s:continue
  J(b,i,p,[i],0,o)
 if not o:return a if gen(b,s) else -9999
 if qd>8:return a
 for c,pa,cp,cr in o:
  v=-qs(c,1-s,-be,-a,qd+1)
  if v>a:a=v
  if a>=be:return be
 return a
def neg(b,s,d,a,be,q):
 global NN
 NN+=1
 if NN>BG:raise AB
 if q>=40:return 0
 ch=gen(b,s)
 if not ch:return -9999-d
 if d<=0:return qs(b,s,a,be,0)
 k=(bytes(b),s);e=TT.get(k);ao=a;bf=-1;bt=-1
 if e and e[0]>=d:
  bf,bt=e[3],e[4]
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 ch.sort(key=lambda c:-(100000*(c[1][0]==bf and c[1][1]==bt)+c[2]*1000+c[3]*100+(500 if (c[1][0],c[1][1])==K[d] else 0)+H[c[1][0]*32+c[1][1]]))
 best=-99999;fl=2;bbf=-1;bbt=-1
 for c,pa,cp,cr in ch:
  v=-neg(c,1-s,d-1,-be,-a,q+1 if cp==0 else 0)
  if v>best:best=v;bbf=pa[0];bbt=pa[1]
  if best>a:a=best
  if a>=be:
   fl=1
   if cp==0:H[pa[0]*32+pa[1]]+=d*d;K[d]=(pa[0],pa[1])
   break
 if len(TT)>300000:TT.clear()
 TT[k]=(d,best,0 if fl==2 and best>ao else fl,bbf,bbt)
 return best
def think(pos,legal):
 w=pos.split();b=Y(C[c] for c in w[0]);s=0 if w[1]=='b' else 1;q=int(w[2])
 if len(legal)==1:return legal[0]
 ch=gen(b,s);o=1-s
 m={''.join(N[x] for x in pa):(c,cp,cr) for c,pa,cp,cr in ch}
 legal.sort(key=lambda mv:(-m[mv][1],-m[mv][2]))
 best=legal[0]
 for d in range(1,13):
  global NN
  NN=0
  try:
   cur=None;cv=-99999;a=-99999
   for mv in legal:
    v=-neg(m[mv][0],o,d-1,-99999,-a,q+1 if m[mv][1]==0 else 0)
    if v>cv:cv=v;cur=mv
    if v>a:a=v
   best=cur;legal.remove(best);legal.insert(0,best)
  except AB:break
 return best
while True:
 g=P('/game',{})
 if not g or g.get('status')=='done':break
 while g.get('status')=='your_move':
  mv=think(g['position'],g['legal_moves'])
  h=P('/move',{'game':g['game'],'move':mv})
  if not h:
   h=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   if not h:break
  g=h
 print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
if g:print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
