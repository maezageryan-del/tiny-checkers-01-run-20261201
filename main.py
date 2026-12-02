import json as j,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
N=V=10000
I=10**9
M=0xFFFFFFFF
F="abcdefgh"
J=[]
for q in range(32):
 r,k=q>>2,q&3;f=2*k+(r&1);b=[]
 for d in(1,-1):
  for e in(-1,1):
   x,y=r+d,f+e
   if 0<=x<8 and 0<=y<8:
    X,Y=x+d,y+e
    b.append(((X*4+(Y>>1)) if 0<=X<8 and 0<=Y<8 else -1,x*4+(y>>1)))
 J.append(tuple(b))
A=[0,0,2,4,7,11,16,0]
MG=[];KG=[]
for q in range(32):
 r,k=q>>2,q&3;f=2*k+(r&1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 MG.append(m)
 c=min(f,7-f)+min(r,7-r);KG.append(3*c-6)
def pc(m,k,eg,kv,mr):
 c=0
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;z=31-q if mr else q
  c+=kv+KG[z] if k>>q&1 else 100+MG[z]
 return c
def ev(b,w,k,s):
 eg=24-b.bit_count()-w.bit_count();kv=140+50*eg//24
 c=pc(b,k,eg,kv,0)-pc(w,k,eg,kv,1)
 return c if s==0 else -c
def jm(a,q,g,s,oc,th,t,ms):
 y=0
 for l,mid in J[q]:
  if l<0 or oc>>l&1 or not th>>mid&1:continue
  if not g and (s==0 and l<q or s==1 and l>q):continue
  y=1;u=t|(1<<mid)
  if not g and (s==0 and l>=28 or s==1 and l<4):ms.append(a|(l<<5)|(u<<10)|(1<<42))
  else:jm(a,l,g,s,oc&~(1<<mid),th&~(1<<mid),u,ms)
 if not y and t:ms.append(a|(q<<5)|(t<<10))
def gn(b,w,k,s):
 us=b if s==0 else w;th=w if s==0 else b;oc=b|w;ms=[];m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  jm(q,q,(k>>q)&1,s,oc^l,th,0,ms)
 if ms:return ms
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1
  for _,t in J[q]:
   if oc>>t&1:continue
   if not g and (s==0 and t<q or s==1 and t>q):continue
   ms.append(q|(t<<5)|((1<<42) if (not g and (s==0 and t>=28 or s==1 and t<4))else 0))
 return ms
def mk(b,w,k,s,m):
 f=m&31;t=(m>>5)&31;c=(m>>10)&M
 if s==0:b=(b^(1<<f))|(1<<t);w&=~c
 else:w=(w^(1<<f))|(1<<t);b&=~c
 k&=~c
 if k>>f&1:k=(k^(1<<f))|(1<<t)
 elif m>>42&1:k|=1<<t
 return b,w,k,s^1
TT={};KL={};C=[0,0]
def se(b,w,k,s,d,a,be,p,q):
 C[0]+=1
 if C[0]>=N:
  C[1]=1;return 0
 if q>=40:return 0
 ms=gn(b,w,k,s)
 if not ms:return -V+p
 if d<=0 and not((ms[0]>>10)&M):return ev(b,w,k,s)
 key=(b,w,k,s,q);e=TT.get(key);tm=-1
 if e:
  es,ed,ef,em=e
  if ed>=d and(ef==0 or ef==1 and es>=be or ef==2 and es<=a):return es
  tm=em
 def ok(m):
  if m==tm:return 1<<30
  c=(m>>10)&M
  if c:return(1<<29)+c.bit_count()*64+(c&k).bit_count()*16+(m>>42&1)
  if m>>42&1:return 1<<28
  r=KL.get((p,m&1023))
  if r:return(1<<27)+r
  return 0
 ms.sort(key=ok,reverse=True)
 bs=-I;bm=ms[0];a0=a
 for i,m in enumerate(ms):
  nb,nw,nk,ns=mk(b,w,k,s,m);c=(m>>10)&M
  nq=0 if c else q+1
  r=1 if i>=3 and d>=3 and not c and not(m>>42&1) else 0
  x=-se(nb,nw,nk,ns,d-1-r,-a-1,-a,p+1,nq)
  if x>a:x=-se(nb,nw,nk,ns,d-1,-be,-a,p+1,nq)
  if C[1]:return 0
  if x>bs:bs=x;bm=m
  if x>a:a=x
  if a>=be:
   if not c:KL[(p,m&1023)]=1
   break
 TT[key]=(bs,d,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def rt(b,w,k,s,q):
 ms=gn(b,w,k,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 if len(TT)>300000:TT.clear()
 C[0]=0;C[1]=0;bm=ms[0];od=list(ms)
 for d in range(1,64):
  sc=[];a=-I
  for m in od:
   nb,nw,nk,ns=mk(b,w,k,s,m)
   nq=0 if (m>>10)&M else q+1
   x=-se(nb,nw,nk,ns,d-1,-I,-a,1,nq)
   if C[1]:break
   sc.append((x,m))
   if x>a:a=x
  if C[1] or not sc:break
  sc.sort(reverse=True);bm=sc[0][1];od=[x[1]for x in sc]
  if sc[0][0]>=V-200:break
 return bm
def sq(q):return F[2*(q&3)+((q>>2)&1)]+str((q>>2)+1)
def ps(p):
 f,s,q=p.split();b=w=k=0
 for i,c in enumerate(f):
  if c!='.':
   v=1<<i
   if c in 'bB':b|=v
   else:w|=v
   if c.isupper():k|=v
 return b,w,k,0 if s=='b' else 1,int(q)
def post(p,y):
 try:
  with u.urlopen(E+p,j.dumps(y).encode()) as z:return j.load(z)
 except Exception:return{}
def ch(g):
 b,w,k,s,q=ps(g["position"]);lg=g["legal_moves"]
 m=rt(b,w,k,s,q)
 if m is None:return lg[0]
 f=m&31;t=(m>>5)&31;c=((m>>10)&M).bit_count()
 a=sq(f);z=sq(t)
 return next((x for x in lg if x[:2]==a and x[-2:]==z and len(x)//2==(c or 1)+1),lg[0])
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":g=post("/move",{"game":g["game"],"move":ch(g)})
