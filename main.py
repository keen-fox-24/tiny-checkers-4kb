import os,json,urllib.request as U
DR=((0,1),(2,3))
NX=[]
for s in range(32):
 r=s>>2;p=s&3
 if r%2==0:st=[s+3 if p>0 else-1,s+4,s-5 if p>0 else-1,s-4]
 else:st=[s+4,s+5 if p<3 else-1,s-4,s-3 if p<3 else-1]
 if r==7:st[0]=st[1]=-1
 if r==0:st[2]=st[3]=-1
 NX.append(st)
PM=[];PK=[]
for s in range(32):
 r=s>>2;f=2*(s&3)+(r&1)
 PM.append([0,4,9,15,22,32,46,0][r]+(5 if f in(3,4)else 3 if f in(2,5)else 0)+(5 if r==0 else 0))
 PK.append(4*(min(r,7-r)+min(f,7-f))-6)
PW=PM[::-1];KW=PK[::-1]
KV=190
def pcs(bb):
 while bb:
  b=bb&-bb;yield b.bit_length()-1;bb^=b
def ev(S):
 a,b,c,e=S
 mt=100*(a.bit_count()-c.bit_count())+KV*(b.bit_count()-e.bit_count());sc=mt
 for bb,tb,sg in((a,PM,1),(c,PW,-1),(b,PK,1),(e,KW,-1)):
  for i in pcs(bb):sc+=sg*tb[i]
 tot=(a|b|c|e).bit_count()
 sc+=mt*(24-tot)//20 if mt>=0 else-((-mt)*(24-tot)//20)
 return sc
def ap(S,s,t,sd,kg,cap):
 v=list(S)
 if cap>=0:
  fm=(1-sd)*2
  if(v[fm]>>cap)&1:v[fm]^=1<<cap
  else:v[fm+1]^=1<<cap
 oi=sd*2+kg;pr=False
 if not kg and(t>=28 or t<=3):
  v[oi]^=1<<s;v[sd*2+1]|=1<<t;pr=True
 else:v[oi]=v[oi]^(1<<s)^(1<<t)
 return tuple(v),pr
def caps(S,s,sd,kg):
 occ=S[0]|S[1]|S[2]|S[3];foe=S[(1-sd)*2]|S[(1-sd)*2+1];out=[]
 for d in((0,1,2,3)if kg else DR[sd]):
  m=NX[s][d];l=NX[m][d]if m>=0 else-1
  if m<0 or l<0:continue
  if(foe>>m)&1 and not(occ>>l)&1:
   NS,pr=ap(S,s,l,sd,kg,m)
   if pr:out.append((NS,(s,l)))
   else:
    sub=caps(NS,l,sd,kg)
    if sub:
     for NS2,P in sub:out.append((NS2,(s,)+P))
    else:out.append((NS,(s,l)))
 return out
def gen(S,sd):
 res=[]
 for kg in(0,1):
  for s in pcs(S[sd*2+kg]):
   for NS,P in caps(S,s,sd,kg):res.append((NS,P,len(P)-1))
 if res:return res
 occ=S[0]|S[1]|S[2]|S[3]
 for kg in(0,1):
  for s in pcs(S[sd*2+kg]):
   for d in((0,1,2,3)if kg else DR[sd]):
    t=NX[s][d]
    if t>=0 and not(occ>>t)&1:
     NS,pr=ap(S,s,t,sd,kg,-1);res.append((NS,(s,t),0))
 return res
TT={};ND=[0];BUD=28000;INF=10**9;MATE=900000
class TO(Exception):pass
def qs(S,sd,al,be,ply,nc):
 ND[0]+=1
 if ND[0]>BUD:raise TO
 if nc>=40:return 0
 ms=gen(S,sd)
 if not ms:return -MATE+ply
 if ms[0][2]==0:
  v=ev(S);return v if sd==0 else-v
 bst=-INF
 for NS,P,cn in ms:
  v=-qs(NS,1-sd,-be,-al,ply+1,0)
  if v>bst:bst=v
  if v>al:al=v
  if al>=be:break
 return bst
def neg(S,sd,dep,al,be,ply,nc):
 ND[0]+=1
 if ND[0]>BUD:raise TO
 if nc>=40:return 0
 if dep<=0:return qs(S,sd,al,be,ply,nc)
 key=S+(sd,);ent=TT.get(key);tm=None
 if ent:
  ed,val,fl,tm=ent
  if ed>=dep:
   if fl==0:return val
   if fl==1:al=max(al,val)
   else:be=min(be,val)
   if al>=be:return val
 ms=gen(S,sd)
 if not ms:return -MATE+ply
 ms.sort(key=lambda m:(m[1]==tm,m[2]),reverse=True)
 bst=-INF;bmv=None;a0=al
 for NS,P,cn in ms:
  v=-neg(NS,1-sd,dep-1,-be,-al,ply+1,0 if cn else nc+1)
  if v>bst:bst=v;bmv=P
  if v>al:al=v
  if al>=be:break
 TT[key]=(dep,bst,2 if bst<=a0 else 1 if bst>=be else 0,bmv)
 return bst
def choose(S,sd,nc):
 ms=gen(S,sd)
 if len(ms)==1:return ms[0]
 if len(TT)>400000:TT.clear()
 ND[0]=0;bst=ms[0];dep=2
 while dep<80:
  try:neg(S,sd,dep,-INF,INF,0,nc)
  except TO:break
  ent=TT.get(S+(sd,))
  if ent:
   for m in ms:
    if m[1]==ent[3]:bst=m
  dep+=1
 return bst
def nm(s):
 r=s>>2;return"abcdefgh"[2*(s&3)+(r&1)]+str(r+1)
def parse(p):
 z=p.split();v=[0,0,0,0]
 for i,ch in enumerate(z[0]):
  k="bBwW".find(ch)
  if k>=0:v[k]|=1<<i
 return tuple(v),0 if z[1]=="b" else 1,int(z[2])
def main():
 u0=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
 def post(path,obj):
  rq=U.Request(u0+path,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"})
  for _ in range(3):
   try:return json.loads(U.urlopen(rq,timeout=60).read())
   except Exception:pass
  raise SystemExit(1)
 st=post("/game",{})
 while st.get("status")!="done":
  if st.get("status")=="your_move":
   S,sd,nc=parse(st["position"])
   mv=choose(S,sd,nc)
   s="".join(nm(x)for x in mv[1])
   if s not in st.get("legal_moves",[s]):s=st["legal_moves"][0]
   st=post("/move",{"game":st["game"],"move":s})
  else:st=post("/game",{})
if os.environ.get("MAKEFUN_ENV_URL"):main()
