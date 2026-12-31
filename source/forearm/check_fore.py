"""Phase 5 checks: forearm turning (whole body) + fist stretch (hand model). python check_fore.py [bad]"""
import sys;sys.path[:0]=['/tmp/b','/tmp/sc','/tmp/w']
import poses5
from poses import *
from ren import CUR
BAD='bad' in sys.argv;S=Skin();R=[]
def ok(k,t,v,lo,hi,u=''):
    g=lo<=v<=hi;R.append(g);print('PASS' if g else 'FAIL',f'{k:6} {t:44} {v:7.1f}{u} [{lo},{hi}]')
used=np.zeros(len(S.V),bool);used[list({a for i,f in enumerate(F) if i not in S.hide for a,_ in f})]=1
dom=np.array(S.segs)[S.w.argmax(1)];rg=lambda *g:used&np.isin(dom,g);pal=lambda s:rg(f'hand.{s}')
for k,g in(('sup',1),('pron',-1)):
    kk='stand' if BAD else k;build(kk,S);V=S.verts(CUR.get(kk));p=S.pos;u=n(p['shoulder.R']-p['elbow.R']);f=n(p['wrist.R']-p['elbow.R'])
    ok(k,'elbow angle',math.degrees(math.acos(u@f)),80,100,'°');ok(k,'upper arm hangs down',math.degrees(math.acos(u[1])),0,12,'°')
    # palm normal from the posed skin: fit hand vertices, sign from thumb and finger direction
    J=lambda b:V[used&(np.array(S.segs)[S.w.argmax(1)]==b)].mean(0)
    fd=n(J('f3-1.R')-p['wrist.R']);la=J('f2-1.R')-J('f5-1.R');la=n(la-fd*(la@fd));d=np.cross(fd,la) # right hand: back of hand
    ok(k,'palm faces '+('up' if g>0 else 'down')+' (deg off)',math.degrees(math.acos(np.clip(-d[1]*g,-1,1))),0,20,'°')
    tr=rg('pelvis','L4','L2','T9');ok(k,'forearm clear of the trunk',1000*cKDTree(V[tr]).query(V[rg('hand.R','radius.R')])[0].min(),3,200,'mm')
import subprocess
from hand import *
P0_,fc,rest,fl,J0,_=arm('R',{});use=np.array(sorted({a for f in fc for a,_ in f}))
def kab(A,B):
    A=A-A.mean(0);B=B-B.mean(0);U,s,V=np.linalg.svd(A.T@B);return V.T@np.diag([1,1,np.linalg.det(V.T@U.T)])@U.T
Z=np.load('/tmp/r2/efist.npz');PR,PL,fR,fL=Z['R'],Z['L'],Z['fR'],Z['fL']
if BAD:PR=arm('R',skinpose(ext=50,straight=1,ab={'all':(5,5,5)}))[0]
HD=use[(rest[use,0]>.45)&(rest[use,0]<.8)&(rest[use,1]<.1)&(rest[use,1]>-.35)];fo=use[(rest[use,0]<-.6)&(rest[use,0]>-1.8)]
q=kab(P0_[fo],PR[fo]).T@kab(P0_[HD],PR[HD]);v=q@np.array([1.,0,0]);ok('efist','wrist bent palm-ward',-math.degrees(math.atan2(v[2],v[0])),44,56,'°')
uL=np.unique(fL);D=cKDTree(PR[use]).query(PL[uL])[0];ok('efist','helper hand touches',100*D.min(),0,6,'mm')
bv=BVHTree.FromPolygons([Vector(p) for p in PR],fR.tolist());pn=0
for p in PL[uL][D<.25]:
    h=bv.find_nearest(Vector(p));pn=min(pn,(Vector(p)-h[0]).dot(h[1]))
ok('efist','helper hand inside the fist',-pn*100,0,4,'mm')
palm=use[(rest[use,0]>.25)&(rest[use,0]<1.0)&(rest[use,2]<-.08)&(rest[use,1]<.15)];ok('efist','fingertips near the palm',max(100*cKDTree(PR[palm]).query(PR[PAD[f]])[0].min() for f in FI),0,40,'mm')
print('ALL PASS' if all(R) else f'{R.count(False)} FAILED',len(R))
