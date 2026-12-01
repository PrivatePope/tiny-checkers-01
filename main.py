import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
F="abcdefgh"
SQ=[F[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)]
IX={s:i for i,s in enumerate(SQ)}
RF=[(i//4,(i%4)*2+i//4%2) for i in range(32)]
PM={'b':1,'B':2,'w':3,'W':4,'.':0}
NB=[[] for _ in range(32)];JP=[[] for _ in range(32)]
for i in range(32):
 r,f=RF[i]
 for d,e in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+d,f+e
  if 0<=a<8 and 0<=b<8:
   NB[i].append((a*4+b//2,d));c,g=r+2*d,f+2*e
   if 0<=c<8 and 0<=g<8:JP[i].append((a*4+b//2,c*4+g//2,d))
def G(b,s):
 C=[];Q=[]
 def D(x,y,t,p,sc):
  n=0
  for m,l,d in JP[x]:
   if p&1 and((s==0)!=(d>0)):continue
   v=y[m]
   if v and(v-1)//2!=s and y[l]==0:
    n=1;z=bytearray(y);z[x]=0;z[m]=0;z[l]=p;w=sc+(170 if v&1==0 else 100)
    if p==1 and l//4==7 or p==3 and l//4==0:C.append((w+40,t+[l]))
    else:D(l,z,t+[l],p,w)
  if not n and len(t)>1:C.append((sc,t))
 for i,p in enumerate(b):
  if not p or(p-1)//2!=s:continue
  h=0
  for m,l,d in JP[i]:
   if p&1 and((s==0)!=(d>0)):continue
   v=b[m]
   if v and(v-1)//2!=s and b[l]==0:h=1;break
  if h:D(i,bytearray(b),[i],p,0)
  elif not C:
   for j,d in NB[i]:
    if p&1 and((s==0)!=(d>0)):continue
    if b[j]==0:Q.append((40 if p==1 and j//4==7 or p==3 and j//4==0 else 0,[i,j]))
 return C or Q
def A(b,m):
 y=bytearray(b);p=y[m[0]];y[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(RF[c][0]-RF[a][0])==2:y[((RF[a][0]+RF[c][0])//2)*4+((RF[a][1]+RF[c][1])//2)//2]=0
 y[m[-1]]=p+1 if p==1 and m[-1]//4==7 or p==3 and m[-1]//4==0 else p
 return bytes(y)
CF=(0,1,2,3,2,1,0,-1)
def V(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r,f=RF[i]
  if p==1:v=100+6*r+CF[f]
  elif p==3:v=-(100+6*(7-r)+CF[f])
  elif p==2:v=150+CF[f]+CF[r]
  else:v=-(150+CF[f]+CF[r])
  t+=v
 t+=t*(24-n)//48
 return t if s==0 else -t
T={};K={};N=[0];CAP=15000
class X(Exception):pass
def S(b,s,d,a,e,o):
 N[0]+=1
 if N[0]>CAP:raise X
 k=(b,s);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1:a=max(a,t[1])
  else:e=min(e,t[1])
  if a>=e:return t[1]
 M=G(b,s)
 if not M:return -9999+o
 if d<=0 and abs(RF[M[0][1][1]][0]-RF[M[0][1][0]][0])!=2:return V(b,s)
 M.sort(key=lambda z:-(z[0]+(60 if tuple(z[1])==K.get(o) else 0)))
 if t and len(t)>3:
  for k2,(sc,mp) in enumerate(M):
   if tuple(mp)==t[3]:M.insert(0,M.pop(k2));break
 a0=a;e0=e;g=-99999;bm=M[0][1]
 for k2,(sc,m) in enumerate(M):
  y=A(b,m)
  if k2==0:v=-S(y,1-s,d-1 if d>0 else 0,-e,-a,o+1)
  else:
   v=-S(y,1-s,d-1 if d>0 else 0,-a-1,-a,o+1)
   if a<v<e:v=-S(y,1-s,d-1 if d>0 else 0,-e,-a,o+1)
  if v>g:g=v;bm=m
  a=max(a,v)
  if a>=e:
   if len(m)==2 and abs(RF[m[1]][0]-RF[m[0]][0])!=2:K[o]=tuple(m)
   break
 if abs(g)<=9000:T[k]=(d,g,0 if a0<g<e0 else 1 if g>=e0 else 2,tuple(bm))
 return g
def R(b,s,M):
 if len(M)==1:return M[0]
 bm=M[0];N[0]=0;sc={tuple(p):v for v,p in G(b,s)}
 for d in range(1,13):
  try:
   g=-99999;bb=bm
   for m in sorted(M,key=lambda m:-(sc.get(tuple(m),0)+(9999 if m==bm else 0))):
    v=-S(A(b,m),1-s,d-1,-99999,99999,1)
    if v>g:g=v;bb=m
   bm=bb
   if g>9000:break
  except X:break
 return bm
while True:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=bytes(PM[c] for c in f[0]);s=0 if f[1]=='b' else 1
  M=[[IX[m[i:i+2]] for i in range(0,len(m),2)] for m in g["legal_moves"]]
  mv=R(b,s,M)
  g=P("/move",{"game":g["game"],"move":''.join(SQ[i] for i in mv)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
