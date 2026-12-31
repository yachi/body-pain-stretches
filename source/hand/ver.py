from pan import *
import os
from scipy.spatial import cKDTree
bad=len(sys.argv)>1
P0,fc,rest,fl,J0,_=arm('R',{})
use=np.array(sorted({a for f in fc for a,_ in f}))
hand=use[(rest[use,0]>.35)&(rest[use,0]<.8)&(np.abs(rest[use,1])<.45)];fore=use[(rest[use,0]<-.6)&(rest[use,0]>-1.8)]
def kab(A,B):
    A=A-A.mean(0);B=B-B.mean(0);U,s,V=np.linalg.svd(A.T@B);return V.T@np.diag([1,1,np.linalg.det(V.T@U.T)])@U.T
def meas(PW):
    R=kab(P0[fore],PW[fore]).T@kab(P0[hand],PW[hand]) # hand relative to forearm
    v=R@np.array([1,0,0]);return math.degrees(math.atan2(v[2],v[0])),math.degrees(math.atan2(v[1],math.hypot(v[0],v[2])))
def bplen(ids,e,r):
    L=0
    for i in ids:
        a,_=part(PN[i]);x=((a-Wc)@Bf.T*SC)[:,0];v,_=bpverts(i,e,r);b=np.linspace(x.min(),x.max(),25);c=np.array([v[(x>=b[k])&(x<=b[k+1])].mean(0) for k in range(24) if ((x>=b[k])&(x<=b[k+1])).any()]);L+=np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
    return L*100/len(ids)
ok=True
def chk(n_,c,v):
    global ok;ok&=bool(c);print(('PASS' if c else 'FAIL'),n_,v)
T={'1s':(62,0),'2as':(28,12),'2bs':(-28,-14),'3s':(0,0)};D={}
for w,t in T.items():
    PW=np.load(f'/tmp/r/{w}_R.npy')
    if bad and w=='1s': PW=(arm('R',dict(ext=-62,straight=1))[0])   # deliberately wrong: flexed instead of extended
    m=meas(PW);D[w]=PW;chk(w+' wrist ext/radial deg (target %s)'%(t,),abs(m[0]-t[0])<4 and abs(m[1]-t[1])<4,np.round(m,1))
Ji=json.load(open('/tmp/r/1s.json'))['J'];g=lambda k:np.array(Ji[k+'.R']);a=math.degrees(math.acos(n(g('lowerarm01')-g('upperarm01'))@n(g('wrist')-g('lowerarm01'))));chk('1 elbow straight (joint angle)',a<8,round(a,1))
# handedness of skin model vs real anatomy: thumb side & palm side
tb=J0['finger1-3.R'];chk('skin model: right hand (thumb radial, thumb pad palmar)',tb[1]>0 and tb[2]<0,np.round(tb,2))
b=lambda i:(cen(i)-Wc)@Bf.T
chk('real anatomy: thumb radial, pisiform palmar+ulnar',b('FJ3198')[1]>0 and b('FJ3382')[2]<0 and b('FJ3382')[1]<0,np.round(b('FJ3382')*1000,1))
for w in('1s','3s'):
    PL=np.load(f'/tmp/r/{w}_L.npy');PW=D[w];fL=json.load(open('/tmp/r/fL.json'));uL=np.array(sorted({a for f in fL for a in f}))
    d,j=cKDTree(PW[use]).query(PL[uL]);bv=BVHTree.FromPolygons([Vector(p) for p in PW],[[a for a,_ in f] for f in fc])
    pen=0
    for p in PL[uL][d<.25]:
        h=bv.find_nearest(Vector(p));s=(Vector(p)-h[0]).dot(h[1]);pen=min(pen,s)
    chk(w+' helper hand touches (mm)',d.min()*100<6,round(d.min()*100,1));chk(w+' penetration <4 mm',-pen*100<4,round(-pen*100,1))
    near=PL[uL][d<.12]-PW[use][j[d<.12]] ;q=PW[use][j[d<.12]].mean(0);G=kab(P0[hand],PW[hand]);loc=G.T@(q-PW[hand].mean(0));cl=G.T@(PL[uL][d<.12].mean(0)-PW[hand].mean(0))
    if w=='3s':
        PLr=arm('L',{})[2];tp=uL[(PLr[uL,0]>1.45)];dt=d[np.isin(uL,tp)];chk('3 fingertips rest on back of hand (mm)',np.percentile(dt,3)*100<8,round(np.percentile(dt,3)*100,1))
    if w=='1s':chk('1 helper is on PALM side',cl[2]<-.05,np.round(cl*100,0))
    else:chk('3 helper is on BACK of hand + LITTLE-finger side',cl[2]>.02 and cl[1]<0,np.round(cl*100,0))
f=lambda ids,p:round(bplen(ids,*p)-bplen(ids,0,0),1)
e1=(-62,0) if bad else (62,0)
FL=['FJ1473','FJ1475','FJ1496'];x=f(FL,e1),f(['FJ1472'],e1);chk('1 flexors lengthen, ECU not stretched (mm)',x[0]>3 and x[1]<=0,x)
x=f(ECR,(28,12)),f(FCU,(-28,-14));chk('2 ECR shortens at start, FCU shortens at end (mm)',x[0]<-1 and x[1]<-1,x)
x=f(['FJ1472'],(0,20)),f(['FJ1472'],(-60,0));chk('AVOID poses lengthen ECU: radial dev / wrist flexion (mm)',x[0]>1 and x[1]>1,x)
for w,m in(('1',(62,0)),('2a',(28,12)),('2b',(-28,-14))):
    v=bpverts('FJ3354',*m)[0].mean(0);s=meas(D[w+'s']);z=(math.degrees(math.atan2(v[2],v[0])),math.degrees(math.atan2(v[1],math.hypot(v[0],v[2]))));chk(w+' anatomy pose = skin pose',max(abs(z[0]-s[0]),abs(z[1]-s[1]))<5,np.round(z,1))
print('ALL PASS' if ok else 'SOME FAIL')
