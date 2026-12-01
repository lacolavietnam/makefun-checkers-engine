import json,os,urllib.request as U
S=[];J=[]
for i in range(32):
 r,f=i>>2,((i&3)<<1)|(i>>2&1)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b;S.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1)
  x,y=r+2*a,f+2*b;J.append(x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1)
def D(v):return(0,1,2,3)if abs(v)==2 else(0,1)if v>0 else(2,3)
PB=[];PK=[]
for i in range(32):
 r,f=i>>2,((i&3)<<1)|(i>>2&1)
 PB.append(100+(0,2,5,8,12,17,23,0)[r]+(5 if 2<=r<=5 and 2<=f<=5 else 0)-(3 if f in(0,7)else 0)+((6,10,4,10)[f>>1]if r==0 else 0))
 PK.append(295+2*(min(f,7-f)+min(r,7-r)))
V={1:PB,2:PK,-1:[-x for x in PB[::-1]],-2:[-x for x in PK[::-1]]}
BUD=12000;N=[0];LM=[10**18];TT={};KL={}
def ev(b):return sum(V[v][i]for i,v in enumerate(b)if v)
def jm(b,i,v,p,c,o):
 e=0
 for d in D(v):
  l=J[i*4+d]
  if l<0 or b[l]:continue
  m=S[i*4+d];w=b[m]
  if not w or(w>0)==(v>0):continue
  e=1;b[m]=0;p.append(l);c.append(m)
  if(v==1 and l>=28)or(v==-1 and l<=3):o.append((tuple(p),tuple(c)))
  else:jm(b,l,v,p,c,o)
  p.pop();c.pop();b[m]=w
 if not e and c:o.append((tuple(p),tuple(c)))
def gen(b,s):
 o=[]
 for i,v in enumerate(b):
  if v and(v>0)==(s>0):b[i]=0;jm(b,i,v,[i],[],o);b[i]=v
 if o:return o
 for i,v in enumerate(b):
  if v and(v>0)==(s>0):
   for d in D(v):
    t=S[i*4+d]
    if t>=0 and not b[t]:o.append(((i,t),()))
 return o
def mk(b,m):
 p,c=m;v=b[p[0]];w=[]
 for x in c:w.append(b[x]);b[x]=0
 b[p[0]]=0;b[p[-1]]=(2 if v>0 else-2)if(v==1 and p[-1]>=28)or(v==-1 and p[-1]<=3)else v
 return v,w
def un(b,m,u):
 p,c=m;v,w=u;b[p[-1]]=0;b[p[0]]=v
 for i,x in enumerate(c):b[x]=w[i]
def ok(b,m):return sum(3 if abs(b[x])==2 else 1 for x in m[1])*10+len(m[1])
def qs(b,s,a,be,q,p):
 N[0]+=1
 if N[0]>LM[0]:raise TimeoutError
 if q>=40:return 0
 m=gen(b,s)
 if not m:return-100000+p
 if not m[0][1]:return ev(b)*s
 z=-10**9
 for x in sorted(m,key=lambda x:-ok(b,x)):
  u=mk(b,x);v=-qs(b,-s,-be,-a,0,p+1);un(b,x,u)
  if v>z:z=v
  if v>a:a=v
  if a>=be:break
 return z
def sr(b,s,d,a,be,q,p):
 N[0]+=1
 if N[0]>LM[0]:raise TimeoutError
 if q>=40:return 0
 m=gen(b,s)
 if not m:return-100000+p
 if d==0:return qs(b,s,a,be,q,p)
 a0=a;k=(tuple(b),s,d);h=TT.get(k);tm=None
 if h:
  v,f,tm=h
  if f==0:return v
  if f==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 z=-10**9;bm=m[0];kl=KL.get(p,())
 ms=sorted(m,key=lambda x:ok(b,x)+(10**6 if x==tm else 9999 if x in kl else 0),reverse=True)
 for x in ms:
  u=mk(b,x);v=-sr(b,-s,d-1,-be,-a,0 if x[1] else q+1,p+1);un(b,x,u)
  if v>z:z,bm=v,x
  if v>a:a=v
  if a>=be:
   if not x[1]:
    l=KL.setdefault(p,[])
    if x not in l:l.insert(0,x);del l[2:]
   break
 TT[k]=(z,2 if z<=a0 else 1 if z>=be else 0,bm)
 return z
def best(b,s,q):
 m=gen(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 N[0]=0;bm=m[0];d=1
 while d<=30:
  LM[0]=10**18 if d==1 else BUD
  try:
   a=-10**9;cb=bm;cv=-10**9
   for x in[bm]+[y for y in m if y!=bm]:
    u=mk(b,x);v=-sr(b,-s,d-1,-10**9,-a,0 if x[1] else q+1,1);un(b,x,u)
    if v>cv:cv,cb=v,x
    if v>a:a=v
   bm=cb
  except TimeoutError:break
  d+=1
 if len(TT)>200000:TT.clear()
 return bm
def nm(s):return"abcdefgh"[((s&3)<<1)|(s>>2&1)]+str((s>>2)+1)
MP={".":0,"b":1,"B":2,"w":-1,"W":-2}
def choose(pos,legal):
 t=pos.split();b=[MP[c]for c in t[0]];s=1 if t[1]=="b"else-1;q=int(t[2])if len(t)>2 else 0
 m=best(b,s,q)
 if m:
  x="".join(nm(i)for i in m[0])
  if x in legal:return x
 g={"".join(nm(i)for i in y[0]):y for y in gen(b,s)}
 c=[x for x in legal if x in g]
 return max(c,key=lambda x:ok(b,g[x]))if c else legal[0]
def post(p,d):
 r=U.Request(os.environ["MAKEFUN_ENV_URL"]+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"})
 return json.load(U.urlopen(r,timeout=30))
def main():
 while 1:
  try:g=post("/game",{})
  except Exception:continue
  if g.get("status")=="done":return
  if g.get("status")!="your_move":continue
  lg=g.get("legal_moves")or[]
  if not lg:continue
  try:post("/move",{"game":g["game"],"move":choose(g["position"],lg)})
  except Exception:pass
if __name__=="__main__":main()
