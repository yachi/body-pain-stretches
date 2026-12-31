"""The 25 muscles no source model has, drawn between bony/soft landmarks of the model itself (right side, then mirrored).
Attachments follow standard anatomy (TA2 names). Not reviewed by an anatomist."""
import pickle,re,numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree as KD
O=pickle.load(open('/tmp/za/z.pkl','rb'));_f=np.load('/tmp/za/fit.npz');Q=np.array([[1,0,0],[0,0,1],[0,-1,0.]]);L=lambda k:O[k][0]@Q.T@(_f['s']*_f['R']).T+_f['t']
A=lambda *p:np.array(p,float);n=lambda v:v/np.linalg.norm(v)
D={};META={};LEN={};KEEP=[]
def tube(P,w,t,nr,N=22,K=10,taper=.45):
    """ribbon with elliptical section along P; w,t half width/thickness; nr = approximate flat-side normal"""
    P=np.asarray(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];s/=s[-1];C=CubicSpline(s,P) if len(P)>2 else (lambda u:P[0]+(P[-1]-P[0])*np.asarray(u)[:,None])
    u=np.linspace(0,1,N);c=C(u);tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);nr=np.broadcast_to(np.asarray(nr,float),c.shape);e=nr-tg*(nr*tg).sum(1,keepdims=True);e/=np.linalg.norm(e,axis=1,keepdims=True);b=np.cross(tg,e)
    W=np.interp(u,np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w)) if np.size(w)>1 else np.full(N,w);th=t*(taper+(1-taper)*np.sin(np.pi*u)**.5);W=W if np.size(w)>1 else W*(taper+(1-taper)*np.sin(np.pi*u)**.5)
    a=np.linspace(0,2*np.pi,K,endpoint=False);v=(c[:,None]+b[:,None]*(np.cos(a)[None,:,None]*W[:,None,None])+e[:,None]*(np.sin(a)[None,:,None]*th[:,None,None])).reshape(-1,3)
    f=[]
    for i in range(N-1):
        for j in range(K):p,q=i*K+j,i*K+(j+1)%K;f+=[(p,p+K,q),(q,p+K,q+K)]
    v=np.r_[v,c[[0]],c[[-1]]];m=N*K;LEN[id(v)]=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()*1e3;KEEP.append(v)
    for j in range(K):f+=[(m,j,(j+1)%K),(m+1,(N-1)*K+(j+1)%K,(N-1)*K+j)]
    return v,np.array(f)
def join(L_):
    V=[];F=[];o=0
    for v,f in L_:V.append(v);F.append(f+o);o+=len(v)
    return np.concatenate(V),np.concatenate(F)
def put(name,parts,o,i,mid=False,rng=None):
    """o,i = (landmark object, point) the two ends must touch; rng = expected length mm"""
    ps_=parts if isinstance(parts,list) else [parts];ln=max(LEN[id(q[0])] for q in ps_)
    v,f=join(parts if isinstance(parts,list) else [parts])
    if mid:D[name]=(v,f);META[name]=dict(o=o,i=i,rng=rng,len=ln);return
    D[name+'.r']=(v,f);D[name+'.l']=(v*A(-1,1,1),f[:,::-1]);META[name+'.r']=dict(o=o,i=i,rng=rng,len=ln)
OUT=A(-1,0,0)
def onto(k,p,off=.001,out=OUT):
    """move points to the outer side of surface k"""
    V=np.concatenate([L(x) for x in (k if isinstance(k,list) else [k])]);r=[]
    for q in np.atleast_2d(p):
        pr=V-(V@out)[:,None]*out-(q-(q@out)*out);d=np.linalg.norm(pr,axis=1);c=V[d<max(.004,np.sort(d)[6])];r.append(q-(q@out)*out+out*((c@out).max()+off))
    return np.array(r)
# ---- ear: extrinsic
S=['Temporalis muscle.r','Temporal bone.r','Superficial layer of temporal fascia.r']
def fan(a0,a1,root,k,w):
    r=[]
    for u in np.linspace(0,1,k):
        a=a0+(a1-a0)*u;p=np.array([a+(root-a)*q for q in(0,.35,.7)]);p=onto(S,p,.0012);r.append(tube(np.r_[p,root[None]+(a-root)[None]*.0+A(0,0,(u-.5)*.008 if abs(a1[2]-a0[2])>abs(a1[1]-a0[1]) else 0)+A(0,(.5-u)*.006 if abs(a1[1]-a0[1])>abs(a1[2]-a0[2]) else 0,0)],[w,w*.8,w*.45],.0006,OUT,14,8))
    return r
put('Auricularis superior muscle',fan(A(-.06,1.652,.012),A(-.06,1.650,-.042),A(-.0755,1.606,-.0205),7,.0045),(S,None),('Eminentia conchae.r',None),rng=(35,60))
put('Auricularis anterior muscle',fan(A(-.06,1.630,.022),A(-.06,1.612,.026),A(-.0735,1.6035,-.001),4,.0035),(S,None),('Anterior notch of auricle.r',None),rng=(20,40))
put('Auricularis posterior muscle',fan(A(-.06,1.592,-.046),A(-.06,1.583,-.044),A(-.0705,1.588,-.0245),2,.003),(['Temporal bone.r','Occipital bone'],None),('Eminentia conchae.r',None),rng=(15,32))
# ---- ear: intrinsic (thin slips on the cartilage)
au=lambda P,w,nr,off,t=.0005:tube(np.array(P)+np.array(nr)*off,w,t,nr,16,8)
fw=n(A(-.8,0,.6))
hx=L('Helix.r');hp=lambda y:hx[(np.abs(hx[:,1]-y)<.0025)&(hx[:,2]>-.012)].mean(0)
put('Helicis major muscle',au([A(-.0735,1.6010,-.0018),A(-.0757,1.6070,-.0030),A(-.0790,1.6130,-.0060)],.0013,fw,.0012),('Helix.r',None),('Helix.r',None),rng=(8,20))
put('Helicis minor muscle',au([A(-.0712,1.5925,-.0105),A(-.0722,1.5958,-.0070),A(-.0732,1.5992,-.0040)],.0012,fw,.0011),('Anterior notch of auricle.r',None),('Anterior notch of auricle.r',None),rng=(5,14))
tg=L('Tragus.r');ty=lambda y:tg[np.abs(tg[:,1]-y)<.003].mean(0)
put('Tragicus muscle',au([ty(1.583),ty(1.588),ty(1.593)],.0024,n(A(-.6,0,.8)),.0014),('Tragus.r',None),('Tragus.r',None),rng=(6,16))
at=L('Antitragus.r');ah=L('Antihelix.r')
put('Antitragicus muscle',au([at[np.abs(at[:,1]-1.5755)<.0025].mean(0),A(-.0775,1.5772,-.0128),ah[ah[:,1]<1.578].mean(0)],.0017,n(A(-1,0,.2)),.0014),('Antitragus.r',None),('Antihelix.r',None),rng=(5,16))
em=L('Eminentia conchae.r');bk=n(A(.35,0,-1));ey=lambda y:em[np.abs(em[:,1]-y)<.004].mean(0);hz=lambda y:hx[(np.abs(hx[:,1]-y)<.004)&(hx[:,2]<-.014)].mean(0)
put('Transverse muscle of auricle',[au([ey(y),(ey(y)+hz(y))/2+bk*.0016,hz(y)],.0014,bk,.0010) for y in(1.583,1.587,1.591,1.595,1.599)],('Eminentia conchae.r',None),('Helix.r',None),rng=(8,22))
cr=L('Crura of antihelix.r');c0=cr[np.abs(cr[:,1]-1.610)<.003].mean(0)
put('Oblique muscle of auricle',[au([ey(1.602)+A(-d,0,0),(ey(1.602)+c0)/2+A(-d,0,0)+bk*.0022,c0+A(-d,0,0)],.0010,bk,.0014) for d in(0,.0022)],('Eminentia conchae.r',None),('Crura of antihelix.r',None),rng=(5,18))
put('Pyramidal muscle of auricle',au([ty(1.594),(ty(1.594)+A(-.0735,1.6015,-.0018))/2,A(-.0735,1.6015,-.0018)],[.0014,.0010,.0005],fw,.0013),('Tragus.r',None),('Anterior notch of auricle.r',None),rng=(4,14))
# ---- middle ear
sh=A(-.0455,1.5919,-.0119)
put('Stapedius muscle',tube([sh+A(.0004,-.0016,-.0062),sh+A(.0002,-.0004,-.0035),sh],[.0009,.0008,.0003],.0008,A(0,1,0),14,10),('Temporal bone.r',None),('Stapes.r',None),rng=(4,9))
tb=L('Auditory tube.r');lo=tb[tb[:,0]>np.quantile(tb[:,0],.35)].mean(0);tend=A(-.0436,1.5948,-.0074)
put('Tensor tympani muscle',[tube([lo+A(-.001,.0030,.0),(lo+tend)/2+A(0,.0016,.0),tend],[.0014,.0017,.0009],.0013,A(0,1,0),20,10),tube([tend,tend+A(-.0014,.0001,-.0010),A(-.0478,1.5938,-.0100)],[.0009,.0005,.0003],.0004,A(0,1,0),10,8)],('Auditory tube.r',None),('Malleus.r',None),rng=(18,32))
# ---- tongue
tv=L('Tongue');tk=KD(tv)
def ring(z,w=.004):q=tv[np.abs(tv[:,2]-z)<w];return q
def dors(z,x):q=ring(z,.005);q=q[np.abs(np.abs(q[:,0])-abs(x))<.005];return A(x,q[:,1].max(),z)
def half(z):q=ring(z);return np.abs(q[:,0]).max()
def low(z,x=0):q=ring(z,.005);return q[:,1].min()
zz=np.array([.024,.032,.040,.048,.056,.064])
put('Superior longitudinal muscle of tongue',[tube(np.array([dors(z,x)-A(0,.0022,0) for z in zz]),.0019,.0014,A(0,1,0),24,10) for x in(-.0085,-.005,-.0017)],('Tongue',None),('Tongue',None),rng=(35,60))
hyv=L('Hyoid bone');hy0=hyv[np.linalg.norm(hyv-A(-.0095,1.519,.027),axis=1).argmin()]+A(0,.001,0)
put('Inferior longitudinal muscle of tongue',tube([hy0,A(-.0100,1.5235,.036),A(-.0098,1.5290,.048),A(-.0075,1.5370,.060),A(-.0045,1.5405,.0665)],.0021,.0021,A(0,1,0),24,10),('Hyoid bone',None),('Tongue',None),rng=(35,60))
put('Transverse muscle of tongue',[tube([A(-.0009,y,z),A(-(half(z)-.0015)*.6,y+.0008,z),A(-(half(z)-.0015),y+.0018,z)],.0010,.0009,A(0,1,0),10,8) for z in(.034,.041,.048,.055,.061) for y in((dors(z,-.002)[1]*.62+low(z)*.38),(dors(z,-.002)[1]*.80+low(z)*.20))],('Tongue',None),('Tongue',None),rng=(8,20))
put('Vertical muscle of tongue',[tube([dors(z,-x)-A(0,.0018,0),(dors(z,-x)*.5+A(-x,low(z)*.35+dors(z,-x)[1]*.65,z)*.5),A(-x,low(z)*.5+dors(z,-x)[1]*.5,z)],.0010,.0008,A(0,0,1),10,8) for z in(.0375,.0445,.0515,.058) for x in(.004,.0085)],('Tongue',None),('Tongue',None),rng=(6,22))
sty=L('Stylohyoid muscle.r');st=sty[sty[:,1]>sty[:,1].max()-.003].mean(0)
put('Styloglossus muscle',tube([st+A(.0015,-.002,.002),A(-.0345,1.557,.003),A(-.0245,1.543,.016),A(-.0170,1.5365,.029),A(-.0155,1.5345,.044),A(-.0118,1.5375,.058)],[.0016,.0026,.0030,.0030,.0024,.0010],.0014,OUT,30,10),('Stylohyoid ligament.r',None),('Tongue',None),rng=(60,95))
sp=L('Soft palate');s0=sp[(sp[:,0]<-.004)&(sp[:,2]<.030)].mean(0)
put('Palatoglossus muscle',tube([s0+A(0,-.0015,0),A(-.0185,1.5555,.0235),A(-.0205,1.5475,.0260),A(-.0165,1.5385,.0290)],[.0030,.0018,.0016,.0024],.0012,A(0,0,1),22,10),('Soft palate',None),('Tongue',None),rng=(18,40))
# ---- face
FR=['Frontal bone','Orbital part of orbicularis oculi.r','Corrugator supercilii.r','Frontalis muscle.r'];FZ=A(0,0,1);FR=[k for k in FR if k in O]
p=onto(FR,[A(-.0115,1.603,0),A(-.0135,1.613,0),A(-.0175,1.6225,0)],.0010,FZ)
put('Depressor supercilii muscle',tube(p,[.0020,.0024,.0034],.0008,FZ,18,10),(FR+['Maxilla.r'],None),(FR,None),rng=(15,30))
dl=L('Depressor anguli oris.r');q=dl[dl[:,1]<1.514];q=q[q[:,0].argmax()]
put('Transversus menti muscle',tube([q,A(q[0]*.55,1.5085,q[2]+.0005),A(0,1.5078,q[2]+.0012),A(-q[0]*.55,1.5085,q[2]+.0005),q*A(-1,1,1)],.0022,.0008,n(A(0,-1,.5)),26,8),('Depressor anguli oris.r',None),('Depressor anguli oris.l',None),mid=True,rng=(18,45))
# ---- trunk
tip=lambda k:(lambda v:v[v[:,0]<v[:,0].min()+.004])(L('Vertebra '+k));T1=lambda a,b:(lambda u,w:(u[u[:,1]<np.quantile(u[:,1],.4)].mean(0),w[w[:,1]>np.quantile(w[:,1],.6)].mean(0)))(tip(a),tip(b))
tp=L('Vertebra T12');t12=tp[(tp[:,0]<-.017)&(tp[:,2]<-.045)];ps=[]
for a,b in(('T10','T11'),('T11','T12'),('T12','L1')):
    u=tip(a) if a!='T12' else t12;w=tip(b) if b!='T12' else t12;ps.append(tube([u[u[:,1].argmin()],(u[u[:,1].argmin()]+w[w[:,1].argmax()])/2+A(0,0,-.001),w[w[:,1].argmax()]],.0026,.0018,A(0,0,1),14,10))
put('Thoracic intertransversarii muscles',ps,(['Vertebra T10','Vertebra T11','Vertebra T12'],None),(['Vertebra T11','Vertebra T12','Vertebra L1'],None),rng=(6,40))
te=L('Testis.r');tc=(te.min(0)+te.max(0))/2;tr=np.ptp(te,0)/2*1.16+.0012;ps=[];ing=L('Inguinal ligament.r');i0=ing[np.abs(ing[:,0]+.070)<.004].mean(0)
for g in np.radians([-70,-25,20,65,110,155]):
    d=A(np.cos(g)*-1,0,np.sin(g));rg=A(-.021,.868,.060);top=tc+A(0,tr[1]*1.25,0)
    ps.append(tube([i0+A(0,.003,.001)+d*.002,A(-.045,.888,.0605)+d*.003,rg+d*.0045,(rg*.45+top*.55)+d*.006,tc+A(0,tr[1]*.75,0)+d*tr*.75,tc+d*tr*1.02,tc-A(0,tr[1]*.72,0)+d*tr*.72,tc-A(0,tr[1]*1.02,0)],.0016,.0006,d+A(0,0,1e-3),44,8))
put('Cremaster muscle',ps,('Inguinal ligament.r',None),('Testis.r',None),rng=(130,220))
# ---- perineum
hb=L('Hip bone.r');rm=hb[(hb[:,1]<.835)&(np.abs(hb[:,2]+.018)<.006)];rm=rm[rm[:,0].argmax()];pr=L('Prostate');ap=pr[pr[:,1]<pr[:,1].min()+.004].mean(0);ap[0]=0
put('Deep transverse perineal muscle',[tube([rm+A(0,.001,dz),(rm+A(0,ap[1]-.003,ap[2]-.0075))/2*A(1,1,1)+A(0,0,0) if 0 else A(rm[0]*.5,(rm[1]+ap[1]-.003)/2,rm[2]*.5+(ap[2]-.0075)*.5+dz*.6),A(-.0008,ap[1]-.003,ap[2]-.0075+dz*.4)],.0034,.0016,A(0,1,0),18,10) for dz in(.004,-.003)],('Hip bone.r',None),('Prostate',None),rng=(18,45))
a=np.linspace(0,2*np.pi,25);rr=[]
for y in(-.0015,-.0048,-.0081):
    c=np.stack([np.cos(a)*.0062,np.full(25,ap[1]+y),ap[2]+np.sin(a)*.0062],1);v,f=tube(c,.0018,.0016,A(0,1,0),40,10,taper=1.);rr.append((v,f))
put('External urethral sphincter',rr,('Prostate',None),('Prostate',None),mid=True,rng=None)
# ---- elbow
hu=L('Humerus.r');bh=hu[hu[:,1]<1.21];cap=L('Articular capsule of elbow joint.r');cb=cap[(cap[:,2]<np.quantile(cap[:,2],.3))];ct=cb[cb[:,1]>np.quantile(cb[:,1],.7)].mean(0)
def bck(x,y):q=bh[(np.abs(bh[:,1]-y)<.009)];o=np.argsort(np.abs(q[:,0]-x)+np.abs(q[:,1]-y)+(q[:,2]>np.median(q[:,2]))*.05)[:3];return A(x,y,q[o,2].mean())
xc=lambda y:(lambda q:(q[:,0].min()+q[:,0].max())/2)(bh[np.abs(bh[:,1]-y)<.005])
put('Articularis cubiti muscle',[tube([bck(xc(1.172)+dx*.6,1.172)-A(0,0,.0010),bck(xc(1.158)+dx,1.158)-A(0,0,.0028),ct+A(dx,.0,-.0028)],.0035,.0011,A(0,0,1),18,10) for dx in(-.006,.002)],('Humerus.r',None),('Articular capsule of elbow joint.r',None),rng=(20,60))
pa=L('Patella.r');ti=L('Tibia.r');q=ti[(ti[:,1]>ti[:,1].max()-.054)&(ti[:,1]<ti[:,1].max()-.040)];tub=q[q[:,2]>q[:,2].max()-.004].mean(0);ax_=pa[pa[:,1]<pa[:,1].min()+.006].mean(0)
PLIG=tube([ax_+A(0,.002,.002),(ax_+tub)/2+A(0,0,.0035),tub+A(0,-.002,.0012)],[.0125,.0115,.0105],.0022,A(0,0,1),18,12)
if __name__=='__main__':
    print(len(META),'muscles',len(D),'meshes');pickle.dump({k:dict(v=v.astype('f4'),f=f,kind='muscle',src='drawn') for k,(v,f) in D.items()}|{'Patellar ligament'+e:dict(v=(PLIG[0]*A(g,1,1)).astype('f4'),f=PLIG[1][:,::g],kind='joint',src='drawn') for e,g in(('.r',1),('.l',-1))},open('/tmp/za/drawn.pkl','wb'));pickle.dump(META,open('/tmp/za/drawn_meta.pkl','wb'))
