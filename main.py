import os,json,urllib.request as u;U=os.getenv('MAKEFUN_ENV_URL')
E=252645135;O=0xf0f0f0f0;M=E|O;L=286331153;R=L<<3
ul=lambda x:((x&E)&~L)<<3|(x&O)<<4
ur=lambda x:(x&E)<<4|((x&O)&~R)<<5
dl=lambda x:((x&E)&~L)>>5|(x&O)>>4
dr=lambda x:(x&E)>>4|((x&O)&~R)>>3
uli=lambda x:(x&O)>>3|(x&E)>>4
uri=lambda x:(x&O)>>4|(x&E)>>5
dli=lambda x:(x&O)<<5|(x&E)<<4
dri=lambda x:(x&O)<<4|(x&E)<<3
A=(ul,ur,dl,dr)
AI=(uli,uri,dli,dri)
C=[0,1,2,3,3,2,1,0]
PM=[4*(i>>2)+C[2*(i&3)+(i>>2&1)] for i in range(32)]
PK=[C[2*(i&3)+(i>>2&1)]+C[i>>2] for i in range(32)]
I=lambda x:x.bit_length()-1
def jr(p,V,D,Y,K,sd,pa,cp,out):
 n=len(out)
 for f in D:
  m=f(p)&Y
  while m:
   b=m&-m;m^=b
   t=f(b)&V
   if t:jr(t,V|b|p,D,Y&~b,K,sd,pa+(I(t),),cp|b,out)
 if cp and len(out)==n:out.append((pa,cp,100*cp.bit_count()+200*(cp&K).bit_count()+(pa[-1]>>2^7*sd==7)))
def gen(B,W,K,sd):
 P=(B,W)[sd]
 Y=(W,B)[sd]
 V=~(B|W)&M
 h=2*sd
 D=A[h:h+2]
 G=A[2-h:4-h]
 DI=AI[h:h+2]
 GI=AI[2-h:4-h]
 out=[]
 Z=((P&~K,D,DI),(P&K,D+G,DI+GI))
 for Q,S,J in Z:
  m=Q
  while m:
   p=m&-m;m^=p
   jr(p,V|p,S,Y,K,sd,(I(p),),0,out)
 if out:return out
 for Q,S,J in Z:
  for f,fi in zip(S,J):
   T=f(Q)&V
   while T:
    t=T&-T;T^=t
    s=fi(t)&Q
    out.append(((I(s),I(t)),0,I(t)>>2^7*sd==7))
 return out
def ap(B,W,K,sd,mv):
 pa,cp=mv[:2];s,e=pa[0],pa[-1]
 if sd==0:B^=(1<<s)|(1<<e);W&=~cp
 else:W^=(1<<s)|(1<<e);B&=~cp
 K&=~cp
 if (K>>s)&1:K^=(1<<s)|(1<<e)
 elif e>>2==7-7*sd:K|=1<<e
 return B,W,K
def ev(B,W,K,sd):
 s=0;ma=0;n=0
 for X,g in ((B,1),(W,-1)):
  while X:
   t=X&-X;X^=t;i=I(t);n+=1
   j=i if g>0 else 28-i+2*(i&3)
   k=(K>>i)&1;a=300 if k else 100
   s+=g*(a+(PK[j] if k else PM[j]));ma+=g*a
 s+=ma*(24-n)//96
 return s*(1,-1)[sd]
class X(Exception):pass
N=0;NB=1e4;TT={};KI=[0]*99;HI={};Z=-1e9
def tp(k,d,al,be):
 t=TT.get(k)
 if not t or t[0]<d:return al,be,None,t and t[3]
 if t[2]==0:return al,be,t[1],t[3]
 if t[2]==1:al=max(al,t[1])
 else:be=min(be,t[1])
 return al,be,t[1] if al>=be else None,t[3]
def sr(B,W,K,sd,d,al,be,pl):
 global N
 N+=1
 if N>NB:raise X
 ky=B|W<<32|K<<64|sd<<96
 al,be,v,tm=tp(ky,d,al,be)
 if v is not None:return v
 mv=gen(B,W,K,sd)
 if not mv:return -9999+pl
 if d<=0:return qs(B,W,K,sd,al,be,pl,mv)
 a0=al
 mv.sort(key=lambda m:(-(m==tm),-m[2],-(KI[pl]==m),-HI.get((sd,m),0)))
 bs=Z;bm=mv[0]
 for m in mv:
  s=-sr(*ap(B,W,K,sd,m),1-sd,d-1,-be,-al,pl+1)
  if s>bs:bs=s;bm=m;al=max(al,s)
  if al>=be:
   KI[pl]=m
   HI[(sd,m)]=min(HI.get((sd,m),0)+d*d+1,1e6)
   break
 if len(TT)>5e5:TT.clear()
 TT[ky]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def qs(B,W,K,sd,al,be,pl,mv=None):
 global N
 N+=1
 if N>NB:raise X
 ky=B|W<<32|K<<64|sd+2<<96
 al,be,v,_=tp(ky,0,al,be)
 if v is not None:return v
 if mv is None:mv=gen(B,W,K,sd)
 if not mv:return -9999+pl
 st=ev(B,W,K,sd)
 a0=al
 if st>=be:al=be
 else:
  if st>al:al=st
  qm=[m for m in mv if m[2]]
  qm.sort(key=lambda m:-m[2])
  for m in qm:
   s=-qs(*ap(B,W,K,sd,m),1-sd,-be,-al,pl+1)
   if s>al:al=s
   if al>=be:break
 if al>=be:al=be
 TT[ky]=(0,al,1 if al>=be else 0 if al>a0 else 2,None)
 return al
def ch(B,W,K,sd):
 global N
 mv=gen(B,W,K,sd)
 if len(mv)<=1:return mv[0] if mv else None
 sc={}
 for d in range(1,65):
  om=mv[:]
  try:
   N=0;al=Z
   for m in mv:
    s=-sr(*ap(B,W,K,sd,m),1-sd,d-1,Z,-al,1)
    sc[m]=s
    if s>al:al=s
   mv.sort(key=lambda m:-sc[m])
   if al>9000:break
  except X:
   mv=om
   break
 return mv[0]
def post(p,o):
 return json.load(u.urlopen(u.Request(U+p,json.dumps(o).encode())))
def nm(i):return chr(97+2*(i&3)+(i>>2&1))+str(i//4+1)
def parse(p):
 B=W=K=0
 for i,c in enumerate(p[:32]):
  if c in 'bB':B|=1<<i
  if c in 'wW':W|=1<<i
  if c in 'BW':K|=1<<i
 return B,W,K,p[33]!='b'
if __name__=='__main__':
 while True:
  g=post('/game',{})
  if g['status']=='done':break
  n=g['game']
  while g['status']=='your_move':
   lg=g['legal_moves']
   B,W,K,sd=parse(g['position'])
   try:
    mv=ch(B,W,K,sd)
    ms=''.join(nm(i) for i in mv[0]) if mv else lg[0]
   except:
    ms=lg[0]
   if ms not in lg:ms=lg[0]
   try:
    g=post('/move',{'game':n,'move':ms})
   except:
    g=post('/game',{})
