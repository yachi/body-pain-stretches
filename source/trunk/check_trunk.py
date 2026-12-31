"""Phase 4 pose checks on posed skin. python check_trunk.py [bad]"""
import sys;sys.path[:0]=['/tmp/b','/tmp/sc']
import poses4
from poses import *
from ren import CUR
BAD='bad' in sys.argv;S=Skin();R=[]
used=np.zeros(len(S.V),bool);used[list({a for i,f in enumerate(F) if i not in S.hide for a,_ in f})]=1
dom=np.array(S.segs)[S.w.argmax(1)];rg=lambda *g:used&np.isin(dom,g)
palm=lambda s:rg(f'hand.{s}',*[f'f{f}-{j}.{s}' for f in '12345' for j in '123'])
arm=lambda s:rg(f'uarm.{s}',f'larm.{s}',f'larm2.{s}',f'radius.{s}');BK_=rg('T9','T4','L2')&(S.V[:,2]<-.035)&(np.abs(S.V[:,0])<.11);TR=rg('pelvis','L4','L2','T9','T4','C7','C5','C3','H')
def ok(k,t,v,lo,hi,u='mm'):
    g=lo<=v<=hi;R.append(g);print('PASS' if g else 'FAIL',f'{k:9} {t:36} {v:7.1f}{u} [{lo},{hi}]')
gap=lambda V,a,b:1000*cKDTree(V[b]).query(V[a])[0].min()
from collections import defaultdict
tri=np.array([[f[0][0],f[j][0],f[j+1][0]] for i,f in enumerate(F) if i not in S.hide for j in range(1,len(f)-1)])
VN=lambda V:(lambda N:N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9))((lambda c:np.stack([np.bincount(tri.ravel(),np.repeat(c[:,q],3),len(V)) for q in range(3)],1))(np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]])))
TT=None
def deep(V,a,b):# share of region a that lies inside the trunk, by winding number
    T_=tri[np.isin(tri,np.where(TR0)[0]).all(1)];P_=V[a];P_=P_[::max(1,len(P_)//250)];w=np.zeros(len(P_))
    for i,p in enumerate(P_):
        A_,B_,C_=(V[T_[:,j]]-p for j in range(3));la,lb,lc=(np.linalg.norm(x,axis=1) for x in(A_,B_,C_));w[i]=np.arctan2((A_*np.cross(B_,C_)).sum(1),la*lb*lc+(A_*B_).sum(1)*lc+(B_*C_).sum(1)*la+(C_*A_).sum(1)*lb).sum()/(2*math.pi)
    return 100*float((np.abs(w)>.5).mean())
TR0=rg('pelvis','L4','L2','T9','T4','C7','C5','C3','H','clav.L','clav.R','scap.L','scap.R')
KS=['neckrot','levsc','scal','neckext','chin','sidebend','tri','bic','hbb','child','cobra'];sv={};rt={}
for k in KS:
    kk='stand' if BAD else k;build(kk,S);sv[k]=S.verts(CUR.get(kk));rt[k]={q:v[:3,:3].copy() for q,v in S.S.items()}
eu=lambda k,a,b:np.degrees(Ro.from_matrix(rt[k][a].T@rt[k][b]).as_rotvec())
e=eu('neckrot','T4','H');ok('neckrot','head turned left',e[1],45,75,'°')
e=eu('levsc','T4','H');ok('levsc','head forward',e[0],20,50,'°');ok('levsc','head turned left',e[1],20,55,'°');ok('levsc','head tilted left',-e[2],8,35,'°')
e=eu('scal','T4','H');ok('scal','head back a little',-e[0],8,30,'°');ok('scal','head tilted left',-e[2],20,45,'°')
ok('neckext','head tipped back',-eu('neckext','T4','H')[0],30,60,'°')
ok('chin','head nods',eu('chin','C3','H')[0],7,25,'°')
k='chin';V=sv[k];build('stand',S);W=S.verts(CUR.get('stand'));h=rg('H');ok(k,'head slides back',1000*(W[h][:,2].mean()-V[h][:,2].mean()),5,50)
k='sidebend';V=sv[k];ok(k,'trunk leans left',-eu(k,'pelvis','T4')[2],25,50,'°');ok(k,'left hand on thigh',gap(V,palm('L'),rg('thigh.L','pelvis')),0,8);ok(k,'right arm past the head',1000*(V[palm('R')][:,1].min()-V[h][:,1].max()),-20,400);ok(k,'feet level',1000*abs(V[rg('foot.L','toes.L')][:,1].min()-V[rg('foot.R','toes.R')][:,1].min()),0,15)
k='tri';V=sv[k];up=rt[k]['uarm.R']@n(S.J['elbow.R']-S.J['shoulder.R']);lo_=rt[k]['larm.R']@n(S.J['wrist.R']-S.J['elbow.R']);ok(k,'right upper arm points up',math.degrees(math.acos(up[1])),0,30,'°');ok(k,'right elbow bent',math.degrees(math.acos(np.clip(up@lo_,-1,1))),115,155,'°');ok(k,'left hand on right elbow',gap(V,palm('L'),arm('R')),0,8);ok(k,'right hand on upper back',gap(V,palm('R'),TR),0,14);ok(k,'right hand not inside the back',deep(V,palm('R'),BK_),0,3,'%')
k='bic';V=sv[k]
for s in 'LR':
    d=rt[k]['uarm.'+s]@n(S.J['elbow.'+s]-S.J['shoulder.'+s]);ok(k,f'arm {s} behind the body',math.degrees(math.atan2(-d[2],-d[1])),25,55,'°')
ok(k,'hands meet',gap(V,palm('L'),palm('R')),0,8)
k='hbb';V=sv[k];ok(k,'right hand on back',gap(V,palm('R'),TR),0,12);ok(k,'right hand not inside the back',deep(V,palm('R'),BK_),0,3,'%');ok(k,'left hand not inside the back',deep(V,palm('L'),BK_),0,3,'%');ok(k,'left hand above right hand',1000*(V[palm('L')][:,1].min()-V[palm('R')][:,1].max()),20,350)
k='child';V=sv[k];fl=V[rg('shank.L','shank.R')][:,1].min()
for s in 'LR':ok(k,f'hand {s} on floor',1000*(V[palm(s)][:,1].min()-fl),-12,12)
ok(k,'buttocks near heels',gap(V,rg('pelvis','thigh.L','thigh.R'),rg('foot.L','foot.R')),0,40);ok(k,'head not through floor',1000*(V[h][:,1].min()-fl),-5,60);ok(k,'feet on floor',1000*(V[rg('foot.L','foot.R','toes.L','toes.R')][:,1].min()-fl),-15,15)
k='cobra';V=sv[k];fl=V[rg('pelvis','thigh.L','thigh.R')][:,1].min()
for s in 'LR':ok(k,f'forearm {s} on floor',1000*(V[arm(s)][:,1].min()-fl),-12,12)
ok(k,'legs on floor',1000*(V[rg('shank.L','shank.R','foot.L','foot.R','toes.L','toes.R')][:,1].min()-fl),-15,20);ok(k,'back arches',-eu(k,'pelvis','T4')[0],25,60,'°')
print('ALL PASS' if all(R) else f'{R.count(False)} FAILED',len(R))
