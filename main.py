import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
def N(s):return s>>2,((s&3)<<1)|(s>>2&1)
def I(r,f):return r*4+((f-(r&1))>>1)
def nm(s):
 r,f=N(s);return 'abcdefgh'[f]+str(r+1)
def pn(s):return I(int(s[1])-1,ord(s[0])-97)
def ap(b,p):
 q=b[:];c=q[p[0]];q[p[0]]='.'
 for a,z in zip(p,p[1:]):
  r,f=N(a);u,v=N(z)
  if abs(u-r)==2:q[I((r+u)//2,(f+v)//2)]='.'
 r,f=N(p[-1])
 q[p[-1]]=c.upper() if (c=='b' and r==7) or (c=='w' and r==0) else c
 return q
def cp(b,s,p):
 r,f=N(s);c=b[s];k=c.isupper()
 d=D if k else D[:2] if c=='b' else D[2:]
 e='w' if c in 'bB' else 'b';o=[]
 for dr,df in d:
  R,F=r+dr,f+df;u,v=r+2*dr,f+2*df
  if 0<=u<8 and 0<=v<8:
   j=I(R,F);l=I(u,v)
   if b[j].lower()==e and b[l]=='.':
    q=b[:];q[l]=q[s];q[s]='.';q[j]='.'
    cr=(c=='b' and u==7) or (c=='w' and u==0)
    if cr:q[l]=c.upper()
    if cr:o.append(p+[l])
    else:
     t=cp(q,l,p+[l]);o+=t if t else [p+[l]]
 return o
def gn(b,t):
 c=[]
 for x,ch in enumerate(b):
  if ch!='.' and (t=='b')==(ch in 'bB'):c+=cp(b,x,[x])
 if c:return c
 s=[]
 for x,ch in enumerate(b):
  if ch!='.' and (t=='b')==(ch in 'bB'):
   r,f=N(x);d=D if ch.isupper() else D[:2] if ch=='b' else D[2:]
   for dr,df in d:
    u,v=r+dr,f+df
    if 0<=u<8 and 0<=v<8 and b[I(u,v)]=='.':s.append([x,I(u,v)])
 return s
A=[0,0,2,4,7,11,16,0]
def ev(b,t):
 s=0
 for x,ch in enumerate(b):
  if ch=='.':continue
  r,f=N(x)
  if ch.islower():
   v=100+A[r if ch=='b' else 7-r]
   if 2<=r<=5 and 2<=f<=5:v+=3
   if f==0 or f==7:v-=1
   if (ch=='b' and r==0) or (ch=='w' and r==7):v+=8 if f in(2,6) else 4 if f==4 else 0
  else:v=300+3*(min(f,7-f)+min(r,7-r))-6
  s+=v if ch in 'bB' else -v
 return s if t=='b' else -s
T={};C=[0]
class X(Exception):pass
def qs(b,t,a,e,p,n,q):
 C[0]+=1
 if C[0]>6000:raise X
 if n>=40:return 0
 v=ev(b,t)
 if v>=e:return v
 if v>a:a=v
 if q>20:return a
 m=gn(b,t)
 if not m:return -100000+p
 if abs(N(m[0][1])[0]-N(m[0][0])[0])!=2:return a
 o='w' if t=='b' else 'b';m.sort(key=len,reverse=True)
 for x in m:
  s=-qs(ap(b,x),o,-e,-a,p+1,0,q+1)
  if s>a:a=s
  if a>=e:break
 return a
def sr(b,t,d,a,e,p,n):
 C[0]+=1
 if C[0]>6000:raise X
 if n>=40:return 0
 k=(tuple(b),t,d);h=T.get(k)
 if h:
  v,f,_=h
  if f==0:return v
  if f==1 and v>=e:return v
  if f==2 and v<=a:return v
 m=gn(b,t)
 if not m:return -100000+p
 if d<=0:return qs(b,t,a,e,p,n,0)
 o='w' if t=='b' else 'b'
 m.sort(key=len,reverse=True)
 if h and h[2] in m:m.remove(h[2]);m.insert(0,h[2])
 v=-10**9;bm=m[0];z=a
 for x in m:
  j=abs(N(x[1])[0]-N(x[0])[0])==2
  s=-sr(ap(b,x),o,d-1,-e,-a,p+1,0 if j else n+1)
  if s>v:v,bm=s,x
  if v>a:a=v
  if a>=e:break
 T[k]=(v,0 if z<v<e else 1 if v>=e else 2,bm)
 return v
def fb(lg):
 def jc(x):
  q=[pn(x[i:i+2]) for i in range(0,len(x),2)]
  return sum(1 for a,z in zip(q,q[1:]) if abs(N(z)[0]-N(a)[0])==2)
 return max(lg,key=jc) if lg else ''
def best(b,t,lg,n):
 m=gn(b,t)
 if len(m)==1:return ''.join(map(nm,m[0]))
 C[0]=0;T.clear();bm=m[0]
 try:
  for d in range(1,40):
   sr(b,t,d,-10**9,10**9,0,n)
   h=T.get((tuple(b),t,d))
   if h:bm=h[2]
 except X:pass
 r=''.join(map(nm,bm))
 return r if r in lg else fb(lg)
def choose(p,lg):
 q=p.split();b=list(q[0]);t=q[1];n=int(q[2]) if len(q)>2 else 0
 return best(b,t,lg,n) if lg else ''
def post(p,d):
 r=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(r,timeout=30))
def main():
 while 1:
  try:g=post('/game',{})
  except Exception:continue
  if g.get('status')=='done':return
  if g.get('status')!='your_move':continue
  lg=g.get('legal_moves') or []
  if not lg:continue
  try:post('/move',{'game':g['game'],'move':choose(g['position'],lg)})
  except Exception:pass
if __name__=='__main__':main()
