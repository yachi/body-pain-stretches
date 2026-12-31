"""Checks the exported meshes, not the pose parameters. `check.py bad` feeds in wrong poses; those checks must FAIL."""
import sys;sys.path.insert(0,'/tmp/w')
from moves import *
bad=len(sys.argv)>1;ok=True;nf=0
def chk(nm,c,v):
    global ok,nf;c=bool(c);ok&=c;nf+=not c;print('PASS' if c else 'FAIL',nm,v)
def kab(A,B):
    A=A-A.mean(0);B=B-B.mean(0);U,s,V=np.linalg.svd(A.T@B);return V.T@np.diag([1,1,np.linalg.det(V.T@U.T)])@U.T
ang=lambda R:math.degrees(math.acos(np.clip((np.trace(R)-1)/2,-1,1)))
P0,fc,rest,fl,J0,_=arm('R',{});use=np.array(sorted({a for f in fc for a,_ in f}))
def seg(b,th=.75):return np.array([int(i) for i,w in W[b+'.R'] if w>th])
SG={f:[seg(f'finger{f}-{j}') for j in '123'] for f in FI};HD=use[(rest[use,0]>.45)&(rest[use,0]<.8)&(rest[use,1]<.1)&(rest[use,1]>-.35)]
fore=use[(rest[use,0]<-.6)&(rest[use,0]>-1.8)]
def flex(P,f):
    H=kab(P0[HD],P[HD]);R=[H]+[kab(P0[s],P[s]) for s in SG[f]];o=[]
    ref=np.cross(J0[f'finger{f}-2.R']-J0[f'finger{f}-1.R'],[0,0,-1.])
    for a,b,r in zip(R,R[1:],SR[f]):
        q=a.T@b;w=np.array([q[2,1]-q[1,2],q[0,2]-q[2,0],q[1,0]-q[0,1]]);s=np.sign(w@ref) or 1;o.append(s*ang(q)+r)
    return np.array(o)
TG={k:v for k,v in G.items()}
for k,t in TG.items():
    P=np.load(f'/tmp/r2/g_{k}.npz')['P']
    if bad and k=='hook':P=np.load('/tmp/r2/g_table.npz')['P']
    e=max(np.abs(flex(P,f)-t).max() for f in FI);chk(f'glide {k}: skin finger joints vs target {t}, worst error deg',e<6,round(e,1))
    M=bpbones({'all':t});e=0
    for f in FI:
        R=[np.eye(3)]+[kab(R0[b],(M[b][:3,:3]@R0[b].T).T+M[b][:3,3]) for b in PH[f][1:]]
        for a,b,r,x in zip(R,R[1:],BR[f],t):
            q=a.T@b;w=np.array([q[2,1]-q[1,2],q[0,2]-q[2,0],q[1,0]-q[0,1]]);e=max(e,abs((np.sign(w@BAX[f]) or 1)*ang(q)+r-x))
    chk(f'glide {k}: anatomy finger joints = same target, worst error deg',e<3,round(e,1))
pen=lambda P,A,B:None
def gap(P,a,b):
    A=[i for i in use if i in set(a)];return cKDTree(P[a]).query(P[b])[0].min()*100
for k,f in(('opp2','2'),('opp5','5')):
    P=np.load(f'/tmp/r2/{k}.npz')['P']
    if bad:P=P0
    chk(f'{k}: thumb pad to finger tip gap (mm)',gap(P,PAD['1'],PAD[f])<6,round(gap(P,PAD['1'],PAD[f]),1))
palm=use[(rest[use,0]>.25)&(rest[use,0]<1.0)&(rest[use,2]<-.08)&(rest[use,1]<.15)]
for k in('fist','sfist'):
    P=np.load(f'/tmp/r2/g_{k}.npz')['P'];d=[gap(P,PAD[f],palm) for f in FI];chk(f'{k}: fingertips reach the palm (mm)',max(d)<30,np.round(d))
Z=np.load('/tmp/r2/ext.npz');PR,PL,fR,fL=Z['R'],Z['L'],Z['fR'],Z['fL']
if bad:PR=arm('R',skinpose(ext=60,straight=1,ab={'all':(18,18,10)}))[0]
R=kab(P0[fore],PR[fore]).T@kab(P0[HD],PR[HD]);v=R@np.array([1.,0,0]);e=math.degrees(math.atan2(v[2],v[0]));chk('ext: wrist bent palm-ward 60 deg',abs(e+60)<4,round(e,1))
uL=np.unique(fL);bv=BVHTree.FromPolygons([Vector(p) for p in PR],fR.tolist());d,j=cKDTree(PR[use]).query(PL[uL]);pn=0
for p in PL[uL][d<.25]:
    h=bv.find_nearest(Vector(p));pn=min(pn,(Vector(p)-h[0]).dot(h[1]))
chk('ext: helper hand touches (mm)',d.min()*100<6,round(d.min()*100,1));chk('ext: penetration <4 mm',-pn*100<4,round(-pn*100,1))
H=kab(P0[HD],PR[HD]);c=H.T@(PL[uL][d<.15].mean(0)-PR[HD].mean(0));chk('ext: helper is on the BACK of the hand',c[2]>.03,np.round(c*100))
def ln(i,ext=0,rad=0,ab=None,th=(0,0,0,0)):
    r=bpverts(i,0,0)[0];v=bpv(i,ext,rad,ab or {'all':(10,10,10)},th)[0];b=np.linspace(r[:,0].min(),r[:,0].max(),25);c=np.array([v[(r[:,0]>=b[q])&(r[:,0]<=b[q+1])].mean(0) for q in range(24) if((r[:,0]>=b[q])&(r[:,0]<=b[q+1])).any()]);return np.linalg.norm(np.diff(c,axis=0),axis=1).sum()*100
s=60 if bad else -60
for i,nm in(('FJ1489','ECRB'),('FJ1490','ECRL'),('FJ1472','ECU')):x=ln(i,s)-ln(i);chk(f'ext: {nm} gets longer (mm)',x>2,round(x,1))
x=ln('FJ1496',-60)-ln('FJ1496');chk('ext: wrist flexor FCR does not get longer (mm)',x<=1,round(x,1))
for i,nm in(('FJ1484','APL'),('FJ1494','EPB')):x=ln(i,0,-30)-ln(i);chk(f'AVOID pose for thumb-side wrist: tilting to little-finger side lengthens {nm} (mm)',x>1,round(x,1))
def mcang(th,ab):M=bpbones(ab,thumbdirs(ab,th));a=M['FJ3350'][:3,:3]@(JC['1'][0]-CMC);b=EN['FJ3352'][1]-EN['FJ3352'][0];return math.degrees(math.acos(n(a)@n(b)))
z={'all':Z4};a0=mcang((0,-15,0,0),z);a1=mcang(P_['L']['th'] if not bad else (0,-15,0,0),z);chk('L: thumb metacarpal opens away from index (deg closed -> open)',a1-a0>8,(round(a0),round(a1)))
P=np.load('/tmp/r2/C.npz')['P'];x=P0[PAD['1']].mean(0),P[PAD['1']].mean(0);t=P[PAD['1']].mean(0);chk('C: thumb sits in front of the palm (mm)',-t[2]*100>35,round(-t[2]*100))
tb=J0['finger1-3.R'];chk('right hand: thumb radial, palmar',tb[1]>0 and tb[2]<0,np.round(tb,2))
print('ALL PASS' if ok else f'{nf} FAILED')
