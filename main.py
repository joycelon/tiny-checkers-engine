import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 with urllib.request.urlopen(U+p,json.dumps(b).encode()) as r:return json.load(r)
S=[]
for s in range(32):
 r=s>>2;f=s%4*2+r%2;a=[]
 for df,dr in ((-1,-1),(1,-1),(-1,1),(1,1)):
  x=f+df;y=r+dr;a.append(y*4+(x-y%2)//2 if 0<=x<8 and 0<=y<8 else -1)
 S.append(a)
J=[[S[S[s][d]][d] if S[s][d]>=0 else -1 for d in range(4)] for s in range(32)]
D=((0,1),(2,3))
PM=[r*6+3-abs(3-f) for r in range(8) for f in range(r%2,8,2)]
PK=[2*(3-abs(3-r)+3-abs(3-f)) for r in range(8) for f in range(r%2,8,2)]
def nm(s):return "abcdefgh"[s%4*2+s//4%2]+str(s//4+1)
def gen(bm,bk,wm,wk,sd):
 om,ok,em,ek=(bm,bk,wm,wk) if sd==0 else (wm,wk,bm,bk)
 own=om|ok;ene=em|ek;emp=~(own|ene)&0xFFFFFFFF
 out=[]
 def jp(s,ene,emp,path,caps,king):
  f=0
  for d in range(4) if king else D[1-sd]:
   m=S[s][d];t=J[s][d]
   if m>=0 and (ene>>m)&1 and t>=0 and (emp>>t)&1:
    f=1
    if not king and t>>2==7-7*sd:out.append((path+(t,),caps|1<<m,1))
    else:jp(t,ene&~(1<<m),emp&~(1<<t)|1<<s,path+(t,),caps|1<<m,king)
  if not f and len(path)>1:out.append((path,caps,0))
 b=own
 while b:
  x=b&-b;b^=x;s=x.bit_length()-1;jp(s,ene,emp|1<<s,(s,),0,(ok>>s)&1)
 if out:return out
 b=own
 while b:
  x=b&-b;b^=x;s=x.bit_length()-1;king=(ok>>s)&1
  for d in range(4) if king else D[1-sd]:
   t=S[s][d]
   if t>=0 and (emp>>t)&1:out.append(((s,t),0,1 if not king and t>>2==7-7*sd else 0))
 return out
def ap(bm,bk,wm,wk,sd,mv):
 p,c,cr=mv;f=p[0];t=p[-1]
 o=[[bm,bk],[wm,wk]][sd];e=[[wm,wk],[bm,bk]][sd]
 o[0]&=~(1<<f)
 if cr or o[1]>>f&1:o[1]&=~(1<<f);o[1]|=1<<t
 else:o[0]|=1<<t
 e[0]&=~c;e[1]&=~c
 return (*o,*e,1-sd) if sd==0 else (*e,*o,1-sd)
def ev(bm,bk,wm,wk):
 n=(bm|bk|wm|wk).bit_count()
 m=100*(bm.bit_count()-wm.bit_count())+175*(bk.bit_count()-wk.bit_count())
 s=m
 for b,t,g in ((bm,PM,1),(wm,PM,-1),(bk,PK,1),(wk,PK,-1)):
  while b:
   x=b&-b;b^=x;i=x.bit_length()-1;s+=g*t[i if g>0 else 31-i]
 return s+m*(24-n)//32
class A(Exception):pass
N=[0];LIM=[15000];TT={};KL=[[0,0] for _ in range(16)];HI={}
def qs(bm,bk,wm,wk,sd,al,be):
 st=ev(bm,bk,wm,wk) if sd==0 else -ev(bm,bk,wm,wk)
 if st>=be:return be
 if st>al:al=st
 ms=gen(bm,bk,wm,wk,sd)
 if not ms or not ms[0][1]:return al
 ms.sort(key=lambda m:-m[1].bit_count())
 for mv in ms:
  N[0]+=1
  if N[0]>LIM[0]:raise A
  v=-qs(*ap(bm,bk,wm,wk,sd,mv),-be,-al)
  if v>al:al=v
  if al>=be:break
 return al
def sr(bm,bk,wm,wk,sd,dep,al,be,pl):
 N[0]+=1
 if N[0]>LIM[0]:raise A
 if dep<=0:return qs(bm,bk,wm,wk,sd,al,be)
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -10000+pl
 k=(bm,bk,wm,wk,sd);t=TT.get(k)
 if t and t[0]>=dep:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>al:al=t[1]
  if t[2]==2 and t[1]<be:be=t[1]
  if al>=be:return t[1]
 ms.sort(key=lambda m:(-m[1].bit_count(),-m[2],0 if m in KL[pl] else 1,-HI.get((sd,m[0][0],m[0][-1]),0)))
 if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
 a0=al;best=-99999;bmv=ms[0]
 for mv in ms:
  v=-sr(*ap(bm,bk,wm,wk,sd,mv),dep-1,-be,-al,pl+1)
  if v>best:best=v;bmv=mv
  if best>al:al=best
  if al>=be:
   if not mv[1]:
    KL[pl][1]=KL[pl][0];KL[pl][0]=mv;HI[(sd,mv[0][0],mv[0][-1])]=HI.get((sd,mv[0][0],mv[0][-1]),0)+dep*dep
   break
 TT[k]=(dep,best,2 if best<=a0 else 1 if best>=be else 0,bmv)
 return best
def choose(pos,plies):
 p=pos.split();s=p[0];sd=p[1]=='w'
 B=[0,0,0,0]
 for i,ch in enumerate(s):
  v="bBwW".find(ch)
  if v>=0:B[v]|=1<<i
 bm,bk,wm,wk=B
 ms=gen(bm,bk,wm,wk,sd)
 if len(ms)==1:return "".join(nm(x) for x in ms[0][0])
 LIM[0]=15000 if plies<100 else 8000
 best=ms[0];N[0]=0
 for dep in range(1,13):
  try:
   cur=-99999;cb=best
   for mv in ms:
    v=-sr(*ap(bm,bk,wm,wk,sd,mv),dep-1,-99999,99999,1)
    if v>cur:cur=v;cb=mv
   best=cb;ms.remove(best);ms.insert(0,best)
  except A:break
 return "".join(nm(x) for x in best[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  mv=choose(g["position"],g["plies"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
print("done",g)
