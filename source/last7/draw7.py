"""The last 7 muscles, drawn between landmarks of the model (right side, then mirrored). Standard attachments; NOT reviewed by an anatomist.
python draw7.py  -> merges into /tmp/za/drawn.pkl.   python draw7.py check [bad] -> checks"""
import sys;AV=sys.argv[1:];exec(open('/tmp/b/draw.py').read().split('# ---- ear: extrinsic')[0]);rng_=None
Z1=A(0,0,1)
# psoas minor: T12/L1 body side -> front-medial face of psoas major -> pecten pubis
o7=n(A(.45,0,.9));pm=onto('Psoas major.r',[A(-.024,1.095,0),A(-.027,1.06,0),A(-.032,1.02,0),A(-.041,.98,0),A(-.049,.945,0),A(-.050,.920,.01)],.0022,o7)
hb=L('Hip bone.r');pec=hb[np.linalg.norm(hb-A(-.0536,.8938,.0071),axis=1).argmin()]
pt=np.r_[[A(-.0235,1.146,-.020),A(-.0225,1.118,-.008)],pm,[pec+A(.001,.0005,.001)]]
put('Psoas minor',tube(pt,[.004,.0075,.0078,.0066,.0045,.0028,.0024,.0024,.0032,.0045],.0028,o7,60,12),(['Vertebra T12','Vertebra L1'],None),('Hip bone.r',None),rng=(220,290))
# articularis genus: front of lower femur -> top of suprapatellar bursa
FM=['Femur.r'];sb=L('Suprapatellar bursa.r');ps=[]
for a,b,y in((-.0985,-.0950,.596),(-.0885,-.0875,.606),(-.0785,-.0800,.594)):
    top=sb[np.abs(sb[:,1]-.535)<.012];e=top[np.abs(top[:,0]-b).argmin()]*A(1,0,1)+A(0,.540,0);p=onto(FM,[A(a,y,0),A((a+b)/2,.568,0)],.0012,Z1);p[1,2]=max(p[1,2],.0135);ps.append(tube([p[0],p[1],e+A(0,.004,.0024),e+A(0,-.010,.0022)],.0042,.0014,Z1,20,10))
put('Articularis genus',ps,('Femur.r',None),('Suprapatellar bursa.r',None),rng=(45,80))
# subcostals: inner face of a lower rib near its angle -> inner face of the rib two above
RB=dict(zip((8,9,10,11,12),('Eighth rib.r','Ninth rib.r','Tenth rib.r','Eleventh rib.r','Twelfth rib.r')))
def inner(r,x,hi):
    v=L(RB[r]);q=v[np.abs(v[:,0]-x)<.0035];q=q[q[:,2]<-.02];y0,y1=q[:,1].min(),q[:,1].max();y=y0+(y1-y0)*hi;s=q[np.abs(q[:,1]-y)<.004];c=s[s[:,2].argmax()];return A(x,y,c[2]+.0012)
ps=[]
for lo,mid,hi in((12,11,10),(11,10,9),(10,9,8)):
    for dx in(0,.009,.018):
        a=inner(lo,-.047-dx,.72);c=inner(hi,-.064-dx,.30);m=inner(mid,-.0555-dx,.5)+A(0,0,.0012);ps.append(tube([a,(a+m)/2+A(0,0,.0006),m,(m+c)/2+A(0,0,.0006),c],.0042,.0011,Z1,24,10))
put('Subcostales muscles',ps,(['Twelfth rib.r','Eleventh rib.r','Tenth rib.r'],None),(['Tenth rib.r','Ninth rib.r','Eighth rib.r'],None),rng=(45,110))
# palmaris brevis: ulnar edge of the central palmar aponeurosis -> skin over the hypothenar eminence
HY=[k for k in O if re.search('^(Abductor digiti minimi of hand|Flexor digiti minimi.* of hand|Opponens digiti minimi.* of hand|Palmar aponeurosis)\\.r$',k)];print(HY);ps=[]
for y in(.843,.836,.829,.822):
    sh=(.843-y)*-.35;p=onto(HY,[A(x-sh*0+(.843-y)*-.0,y+(x+.267)*.12,0) for x in(-.267,-.259,-.251,-.244,-.238)],.0012,Z1);ps.append(tube(np.r_[p,[p[-1]+A(.0045,.0005,-.0055)]],.0029,.0009,Z1,22,10))
put('Palmaris brevis muscle',ps,('Palmar aponeurosis.r',None),('Abductor digiti minimi of hand.r',None),rng=(24,48))
# perineum
def sheet(G,out,t=.0011,N=26):
    """closed shell over a grid G[i][j] of points (i along fibre start row, j along fibre); out(p) = outward normal"""
    G=np.asarray(G,float);r=np.linspace(0,1,G.shape[0]);c=np.linspace(0,1,G.shape[1]);a=np.linspace(0,1,N);H=CubicSpline(c,CubicSpline(r,G,axis=0)(a),axis=1)(a)
    nn=np.cross(np.gradient(H,axis=0),np.gradient(H,axis=1));nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-12
    if (nn*out(H)).sum()<0:nn=-nn
    u=np.sin(np.pi*np.clip(a*.94+.03,0,1))**.45;th=t*np.minimum(u[:,None],u[None,:]);rip=1+.10*np.sin(a*np.pi*2*7)[:,None];T=H+nn*(th*rip)[...,None];B=H-nn*(th*.4)[...,None]
    v=np.r_[T.reshape(-1,3),B.reshape(-1,3)];M_=N*N;f=[]
    for x in range(N-1):
        for y in range(N-1):p,q,w,z=x*N+y,x*N+y+1,(x+1)*N+y,(x+1)*N+y+1;f+=[(p,w,q),(q,w,z),(M_+p,M_+q,M_+w),(M_+q,M_+z,M_+w)]
    ed=[(0,k) for k in range(N)]+[(k,N-1) for k in range(1,N)]+[(N-1,k) for k in range(N-2,-1,-1)]+[(k,0) for k in range(N-2,0,-1)];e=[x*N+y for x,y in ed]
    for a_,b_ in zip(e,e[1:]+e[:1]):f+=[(a_,b_,M_+a_),(b_,M_+b_,M_+a_)]
    f=np.array(f);c0=v-v.mean(0);tp=f[:2*(N-1)**2:1][0];g=np.cross(v[tp[1]]-v[tp[0]],v[tp[2]]-v[tp[0]])
    if g@nn[0,0]<0:f=f[:,::-1]
    LEN[id(v)]=np.linalg.norm(np.diff(H[N//2],axis=0),axis=1).sum()*1e3;KEEP.append(v);return v,f
cs=L('Corpus spongiosum of penis');cc=L('Corpus cavernosum of penis')
PB=A(-.0008,.8095,-.0252) # perineal body: just behind the bulb, in front of the external anal sphincter
q=hb[(np.abs(hb[:,2]+.038)<.006)&(hb[:,1]<.836)];i0=q[q[:,0].argmax()]
put('Superficial transverse perineal muscle',tube([i0,i0*.5+PB*.5+A(0,-.0008,0),PB],[.0030,.0036,.0034],.0016,A(0,1,0),20,10),('Hip bone.r',None),('Corpus spongiosum of penis',None),rng=(28,50))
cr=lambda z:(lambda q:(q.min(0)+q.max(0))/2)(cc[(np.abs(cc[:,2]-z)<.004)&(cc[:,0]<-.002)])
Zs=[-.030,-.022,-.014,-.006,.002,.009];G=[]
i1=i0+A(-.002,-.006,-.006);i1=hb[np.linalg.norm(hb-i1,axis=1).argmin()]
for g in np.radians([-25,-60,-95,-130]):# angle round the crus: medial -> underside -> lateral
    G.append([i1*.999+A(np.cos(g)*.0016,np.sin(g)*.0016,.0015)]+[cr(z)+A(np.cos(g),np.sin(g),0)*(.0058-.0010*(z>0)) for z in Zs])
put('Ischiocavernosus muscle',sheet(G,lambda H:H-np.array([cr(-.01)[0],.830,-.01]),.0013),('Hip bone.r',None),('Corpus cavernosum of penis',None),rng=(40,75))
G=[]
for z in(-.0215,-.0165,-.0115,-.0065,-.0015,.0035,.0085):
    s_=lambda z_:cs[np.abs(cs[:,2]-z_)<.005];a,b,c=s_(z),s_(z+.005),s_(z+.010);yb,xb=a[:,1].min(),a[:,0].min()
    G.append([A(-.0005,yb-.0010,z),A(xb*.70-.0008,yb+.0008,z+.0015),A(b[:,0].min()-.0014,(b[:,1].min()+b[:,1].max())/2,z+.005),A(c[:,0].min()*.72,c[:,1].max()+.0008,z+.010)])
put('Bulbospongiosus muscle',sheet(G,lambda H:H-np.array([0,.811,-.004]),.0011),('Corpus spongiosum of penis',None),('Corpus spongiosum of penis',None),rng=(15,40))
if __name__=='__main__' and AV[:1]==['check']:
    src=open('/tmp/b/check_draw.py').read();sys.argv=['x']+AV[1:];exec(src.replace('from draw import *','').replace("sys.path[:0]=['/tmp/b'];",''))
elif __name__=='__main__':
    P='/tmp/za/drawn.pkl';dr=pickle.load(open(P,'rb'));dr.update({k:dict(v=v.astype('f4'),f=f,kind='muscle',src='drawn') for k,(v,f) in D.items()});pickle.dump(dr,open(P,'wb'));print(len(dr),list(D))
