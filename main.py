import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
def S(f,r):
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
CAP=[[] for _ in range(32)];STP=[[] for _ in range(32)];JM={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for df,dr in ((-1,-1),(1,-1),(-1,1),(1,1)):
  a=S(f+df,r+dr);l=S(f+2*df,r+2*dr)
  if a>=0:STP[i].append((a,dr))
  if a>=0 and l>=0:CAP[i].append((a,l,dr));JM[i,l]=a
N2I={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;N2I[F[f]+str(r+1)]=i
MP=[0]*32;KP=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 a=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:a+=3
 if f==0 or f==7:a-=1
 if r==0:a+=8 if f in(2,6) else 4 if f==4 else 0
 MP[i]=a
 KP[i]=3*(min(f,7-f)+min(r,7-r))-6
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+MP[i]
  elif p==2:s+=130+KP[i]
  elif p==-1:s-=100+MP[31-i]
  elif p==-2:s-=130+KP[31-i]
 return s
def cap(b,i,sd,path):
 out=[];p=b[i];man=abs(p)==1
 for a,l,dr in CAP[i]:
  if man and dr!=sd:continue
  if b[a]*sd<0 and not b[l]:
   q=b[a];b[i]=0;b[a]=0;b[l]=p
   if man and (l//4==7 if sd>0 else l//4==0):out.append(tuple(path+[l]))
   else:
    r=cap(b,l,sd,path+[l]);out+=r if r else [tuple(path+[l])]
   b[i]=p;b[a]=q;b[l]=0
 return out
def gen(b,sd):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*sd>0:
   c+=cap(b,i,sd,[i])
   if not c:
    k=abs(p)==2
    for a,dr in STP[i]:
     if (k or dr==sd) and not b[a]:m.append((i,a))
 return c or m
def app(b,m,sd):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:n[JM[a,c]]=0
 if abs(p)==1 and (m[-1]//4==7 if sd>0 else m[-1]//4==0):p*=2
 n[m[-1]]=p
 return n
def og(b,sd,m):
 p=b[m[0]]
 if abs(p)==2:return KP[m[-1]]-KP[m[0]]
 a=MP[m[-1]]-MP[m[0]] if sd>0 else MP[31-m[-1]]-MP[31-m[0]]
 if m[-1]//4==7 and sd>0 or m[-1]//4==0 and sd<0:a+=80
 return a
N=0;BUD=30000;TT={}
class Stop(Exception):pass
def qs(b,sd,al,be,ply):
 global N
 N+=1
 if N>BUD:raise Stop
 mv=gen(b,sd)
 if not mv:return -100000+ply
 if ply>16:return ev(b)*sd
 if len(mv[0])<3:return ev(b)*sd
 mv.sort(key=len,reverse=True)
 best=-10**9
 for m in mv:
  s=-qs(app(b,m,sd),-sd,-be,-al,ply+1)
  if s>best:best=s
  if best>al:al=best
  if al>=be:break
 return best
def srch(b,sd,d,al,be,ply):
 global N
 N+=1
 if N>BUD:raise Stop
 k=(tuple(b),sd)
 e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 mv=gen(b,sd)
 if not mv:return -100000+ply
 if d<=0:return qs(b,sd,al,be,ply)
 a0=al
 mv.sort(key=lambda m:(len(m),og(b,sd,m)),reverse=True)
 best=-10**9
 for i,m in enumerate(mv):
  if i:
   s=-srch(app(b,m,sd),-sd,d-1,-al-1,-al,ply+1)
   if al<s<be:s=-srch(app(b,m,sd),-sd,d-1,-be,-al,ply+1)
  else:s=-srch(app(b,m,sd),-sd,d-1,-be,-al,ply+1)
  if s>best:best=s
  if best>al:al=best
  if al>=be:break
 if abs(best)<90000:TT[k]=(d,best,2 if best<=a0 else 1 if best>=be else 0)
 return best
def choose(b,sd,legal):
 global N,BUD
 if len(legal)==1:return legal[0]
 if len(TT)>120000:TT.clear()
 BUD=60000 if sum(1 for p in b if p)<=8 else 30000
 ms=[tuple(N2I[s[i:i+2]] for i in range(0,len(s),2)) for s in legal]
 ms.sort(key=lambda m:(len(m),og(b,sd,m)),reverse=True)
 best=ms[0]
 N=0
 for d in range(1,13):
  try:
   cur=None;cb=-10**9;al=-10**9
   for m in ms:
    v=-srch(app(b,m,sd),-sd,d-1,-10**9,-al,1)
    if v>cb:cb=v;cur=m
    if cb>al:al=cb
   best=cur
  except Stop:break
 return "".join(F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in best)
MPD={".":0,"b":1,"B":2,"w":-1,"W":-2}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();b=[MPD[c] for c in t[0]];sd=1 if t[1]=="b" else -1
  g=post("/move",{"game":g["game"],"move":choose(b,sd,g["legal_moves"])})
