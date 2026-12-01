import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(urllib.request.urlopen(q))
F="abcdefgh";NM=[];ST=[];JP=[];PM=[];PK=[];MIR=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4)%2
 NM.append(F[f]+str(r+1));MIR.append((7-r)*4+(7-f-(7-r)%2)//2)
 PM.append(r*2+(4 if f in(3,4) else 2 if f in(2,5) else 0)+(4 if r==0 else 6 if r==6 else 0))
 PK.append(int(10-2*(abs(f-3.5)+abs(r-3.5))))
 st=[];jp=[]
 for df,dr in((1,1),(1,-1),(-1,1),(-1,-1)):
  f1,r1=f+df,r+dr
  if 0<=f1<8 and 0<=r1<8:
   t=r1*4+(f1-r1%2)//2;st.append((dr,t));f2,r2=f+2*df,r+2*dr
   if 0<=f2<8 and 0<=r2<8:jp.append((dr,t,r2*4+(f2-r2%2)//2))
 ST.append(st);JP.append(jp)
def jd(own,ene,K,sq,king,fwd,path,cap,out):
 ext=0
 for dr,mid,land in JP[sq]:
  if (not king and dr!=fwd) or not (ene>>mid)&1 or (own|ene)>>land&1:continue
  ext=1;nene=ene^(1<<mid);nK=K&~(1<<mid)
  if not king and (land>=28 or land<4):out.append((path+[land],own|(1<<land),nene,nK|(1<<land),1))
  else:jd(own,nene,nK,land,king,fwd,path+[land],1,out)
 if not ext and cap:out.append((path,own|(1<<sq),ene,K|(1<<sq) if king else K,1))
def gen(B,W,K,side):
 own,ene=(B,W) if side==0 else (W,B);fwd=1 if side==0 else -1;caps=[];qui=[];occ=own|ene;m=own
 while m:
  l=m&-m;sq=l.bit_length()-1;m^=l;king=1 if (K>>sq)&1 else 0
  jd(own^l,ene,K&~l,sq,king,fwd,[sq],0,caps)
  for dr,t in ST[sq]:
   if (king or dr==fwd) and not (occ>>t)&1:
    nK=K
    if king:nK=K^l|(1<<t)
    elif t>=28 or t<4:nK=K|(1<<t)
    qui.append(([sq,t],own^l|(1<<t),ene,nK,0))
 return caps,qui
def ev(B,W,K):
 s=0;b=B
 while b:
  l=b&-b;i=l.bit_length()-1;b^=l;s+=(200+PK[i]) if (K>>i)&1 else 100+PM[i]
 w=W
 while w:
  l=w&-w;i=l.bit_length()-1;w^=l;s-=(200+PK[i]) if (K>>i)&1 else 100+PM[MIR[i]]
 nb=B.bit_count();nw=W.bit_count()
 return s+(nb-nw)*(24-nb-nw)
TT={};ND=[0];BUD=[30000]
class TO(Exception):pass
def S(B,W,K,side,dep,al,be,nc,ply,q):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 if nc>=40:return 0
 caps,qui=gen(B,W,K,side)
 if not caps and not qui:return -100000+ply
 if caps and (dep>0 or q<12):mv=caps
 elif dep<=0:return ev(B,W,K) if side==0 else -ev(B,W,K)
 else:mv=qui
 key=(B,W,K,side);hit=TT.get(key);tp=None
 if hit and dep>0:
  if hit[0]>=dep:
   if hit[2]==0:return hit[1]
   if hit[2]==1:al=max(al,hit[1])
   else:be=min(be,hit[1])
   if al>=be:return hit[1]
  tp=hit[3]
 def ok(m):
  if tp is not None and m[0]==tp:return -99
  if m[4]:return -50-len(m[0])
  d=m[0][1];return -(PM[d] if side==0 else PM[MIR[d]])
 mv.sort(key=ok)
 best=-10**9;bp=None;oa=al
 for path,nown,nene,nK,isc in mv:
  nB,nW=(nown,nene) if side==0 else (nene,nown)
  v=-S(nB,nW,nK,1-side,dep-1,-be,-al,0 if isc else nc+1,ply+1,q+1 if dep<=0 else 0)
  if v>best:best=v;bp=path
  if v>al:al=v
  if al>=be:break
 if dep>0:TT[key]=(dep,best,1 if best>=be else 0 if best>oa else 2,bp)
 return best
def choose(pos):
 f=pos.split();B=W=K=0
 for i,c in enumerate(f[0]):
  if c=="b":B|=1<<i
  elif c=="w":W|=1<<i
  elif c=="B":B|=1<<i;K|=1<<i
  elif c=="W":W|=1<<i;K|=1<<i
 side=0 if f[1]=="b" else 1;nc=int(f[2])
 caps,qui=gen(B,W,K,side);mv=caps or qui
 if len(mv)==1:return "".join(NM[s] for s in mv[0][0])
 ND[0]=0;BUD[0]=12000+(24-(B|W).bit_count())*900;best=mv[0][0];vals={}
 for dep in range(1,60):
  try:
   al=-10**9;bv=-10**9;nb=best
   for path,nown,nene,nK,isc in mv:
    nB,nW=(nown,nene) if side==0 else (nene,nown)
    v=-S(nB,nW,nK,1-side,dep-1,-10**9,-al,0 if isc else nc+1,1,0)
    vals[tuple(path)]=v
    if v>bv:bv=v;nb=path
    if v>al:al=v
   best=nb;mv.sort(key=lambda m:-vals.get(tuple(m[0]),-10**9))
  except TO:break
 return "".join(NM[s] for s in best)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=choose(g["position"])
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":m})
