"""Checks on the posed meshes themselves, not on the pose numbers.  python check_body.py [bad]
bad = every move is replaced by plain standing; the checks must then fail."""
import sys;sys.path[:0]=['/tmp/b','/tmp/sc']
from poses import *
from ren import CUR,hlset
BADRUN='bad' in sys.argv;S=Skin();A_=Anat();R=[]
used=np.zeros(len(S.V),bool);used[list({a for f in F for a,_ in f})]=1
dom=np.array(S.segs)[S.w.argmax(1)];wm=S.w.max(1)
def reg(*g): # the most rigid skin of a segment
    for t in(.97,.9,.8,.7,.6,.5,.4):
        r=used&np.isin(dom,g)&(wm>t)
        if r.sum()>=30:return r
    return r
def kab(P,Q):
    p,q=P.mean(0),Q.mean(0);u,s,vt=np.linalg.svd((P-p).T@(Q-q));d=np.sign(np.linalg.det(vt.T@u.T));return vt.T@np.diag([1,1,d])@u.T,p,q
def ok(k,t,v,lo,hi,u='°'):
    g=lo<=v<=hi;R.append(g);print(('PASS' if g else 'FAIL'),f'{k:10} {t:34} {v:7.1f}{u}  [{lo},{hi}]')
def bone(i,m):return kab(A_.P[i],m.verts(i))[0]
B_=dict(thR='FJ3365',shR='FJ3387',pel='FJ3152',occ='FJ3309',huR='FJ3368',taR='FJ3360',sc='FJ3384',thL='FJ3259',shL='FJ3282')
def flex(Ra,Rb,ax=None):# sagittal angle of the segment's long axis relative to parent
    d=Ra.T@Rb@(-Y if ax is None else ax);return math.degrees(math.atan2(d[2],-d[1]))
ks=['stand','neckside','neckfwd','twist','pec','cross','kneechest','fig4','ham','lunge','quad','calf','calfbent','plantar'];sv={};av={};bl={};ln={}
for k in ks:
    kk='stand' if BADRUN else k
    build(kk,S);sv[k]=S.verts(CUR.get(kk));build(kk,A_);bl[k]={n_:bone(i,A_) for n_,i in B_.items()};ln[k]={i:A_.length(i) for i in set().union(*[hlset(q,A_) for q in ks])};av[k]={i:A_.verts(i) for i in B_.values()}
def seg(k,g):return kab(S.V[reg(g)],sv[k][reg(g)])[0]
def gap(k,a,b,q=0):
    d=cKDTree(sv[k][b]).query(sv[k][a])[0];return 1000*d.min()
palm=lambda s:used&np.isin(dom,[f'hand.{s}']+[f'f{f}-{j}.{s}' for f in '2345' for j in '123'])
def up(k,i):return 100*(ln[k][i]/ln['stand'][i]-1)
ang=lambda R_:np.degrees(Ro.from_matrix(R_).as_rotvec())
# both models agree
for k in ks[1:]:
    if k in('fig4','plantar'):continue # thigh points sideways, compared by contact below
    e=(abs(flex(bl[k]['pel'],bl[k]['thR'],n(A_.J['knee.R']-A_.J['hip.R']))-flex(seg(k,'pelvis'),seg(k,'thigh.R'),n(S.J['knee.R']-S.J['hip.R']))))
    ok(k,'hip flexion, skin vs bones',e,0,12)
h=lambda k:flex(bl[k]['pel'],bl[k]['thR']);kn=lambda k:-flex(bl[k]['thR'],bl[k]['shR'])
nb=lambda k:ang(bl[k]['pel'].T@bl[k]['occ'])
ok('neckside','head tilt to the left',-nb('neckside')[2],28,45);ok('neckside','no forward roll',abs(nb('neckside')[0]),0,6)
ok('neckfwd','chin toward chest',nb('neckfwd')[0],35,55)
t=seg('twist','T4');ok('twist','upper trunk turns right',-ang(seg('twist','pelvis').T@t)[1],25,50)
d=bl['pec']['huR']@(-Y);d=seg('pec','pelvis').T@d;ok('pec','upper arm raised to the side',math.degrees(math.acos(np.clip(-d[1],-1,1))),75,100);ok('pec','upper arm behind chest line',-math.degrees(math.atan2(d[2],-d[0])),15,50)
d=bl['cross']['huR']@(-Y);ok('cross','arm crosses the chest',math.degrees(math.atan2(d[0],d[2])),25,60)
ok('kneechest','hip flexion',h('kneechest'),110,140);ok('ham','hip flexion',h('ham'),80,105);ok('ham','knee nearly straight',kn('ham'),-3,20)
ok('lunge','hip extension',-h('lunge'),12,35);ok('lunge','trunk upright',abs(ang(seg('lunge','T4'))[0]),0,12)
ok('quad','knee flexion',kn('quad'),120,155);ok('quad','hip not flexed',h('quad'),-25,5)
x=seg('fig4','thigh.R')@X;tw=seg('fig4','pelvis').T@seg('fig4','thigh.R');sh=seg('fig4','shank.R')@(-Y);ok('fig4','shin lies across (sideways part)',math.degrees(math.asin(np.clip(sh[0],-1,1))),55,90)
def dors(k):
    a=bl[k]['shR'];f=bl[k]['taR'];r=a.T@f;return -ang(r)[0]
ok('calf','ankle bends up, knee straight',dors('calf'),20,35);ok('calf','knee straight',abs(kn('calf')),0,6);ok('calfbent','ankle bends up, knee bent',dors('calfbent'),20,38);ok('calfbent','knee bent',kn('calfbent'),25,50)
# contact on the skin mesh
th=lambda s:used&np.isin(dom,['thigh.'+s,'shank.'+s]);ft=lambda s:used&np.isin(dom,['foot.'+s,'toes.'+s])
for k,a,b,n_ in(('kneechest',palm('R'),th('R'),'right hand on shin'),('kneechest',palm('L'),th('R'),'left hand on shin'),('fig4',palm('R'),th('L'),'right hand behind thigh'),('fig4',palm('L'),th('L'),'left hand behind thigh'),('fig4',ft('R')|th('R'),th('L'),'ankle on thigh'),('ham',palm('R'),th('R'),'right hand behind thigh'),('ham',palm('L'),th('R'),'left hand behind thigh'),('quad',palm('R'),ft('R')|th('R'),'hand holds ankle'),('plantar',palm('R'),ft('R'),'hand on toes'),('plantar',th('R')|ft('R'),th('L'),'ankle rests on thigh'),('cross',palm('L'),used&np.isin(dom,['uarm.R','larm.R','larm2.R']),'hand holds elbow'),('lunge',palm('L'),th('L'),'hand on front thigh')):ok(k,n_,gap(k,a,b),0,12,'mm')
lo=lambda k,m:sv[k][m,1].min()*1000
for k in('calf','calfbent'):ok(k,'both feet on one floor',abs(lo(k,ft('L'))-lo(k,ft('R'))),0,8,'mm')
ok('calf','heel stays down',sv['calf'][ft('R')&(S.V[:,2]<.0),1].min()*1000-lo('calf',ft('R')),-1,8,'mm')
ok('lunge','knee and front foot on one floor',abs(lo('lunge',th('R'))-lo('lunge',ft('L'))),0,12,'mm')
# origin-to-insertion distance of the muscle shown, each end carried by its own bone, against standing
heel=lambda:(lambda v:v[v[:,1]<v[:,1].min()+.012].mean(0))(A_.P['FJ1405'])
def ends(i):
    r=A_.P[i];u=np.linalg.svd(r-r.mean(0),full_matrices=False)[2][0];t=(r-r.mean(0))@u;w=.06*np.ptp(t);return [r[t<t.min()+w].mean(0),r[t>t.max()-w].mean(0)]
AT={'FJ1532':('scap.R','C2'),'FJ1521':('clav.R','H'),'FJ1538':('T4','H'),'FJ1536':('scap.R','T3'),'FJ1464':('uarm.R','T5'),'FJ1513':('uarm.R','scap.R'),'FJ1500':('uarm.R','scap.R'),'FJ1418':('thigh.R','pelvis'),'FJ1428':('thigh.R','pelvis'),'FJ1435':('shank.R','pelvis'),'FJ1436':('shank.R','pelvis'),'FJ1395':('shank.R','pelvis'),'FJ1431':('thigh.R','L2'),'FJ1433':('shank.R','pelvis'),'FJ1442':('shank.R','thigh.R'),'FJ1394':('foot.R','thigh.R'),'FJ1437':('foot.R','shank.R'),'FJ1413':('foot.R','toes.R')}
wt={i:cKDTree(A_.P[i]) for i in AT};D={}
for k in ks:
    build('stand' if BADRUN else k,A_)
    for i,(d_,p_) in AT.items():
        e=ends(i);tr=lambda q:np.linalg.norm(np.concatenate([A_.P[b] for b in A_.bones if A_.bones[b]==d_])-q,axis=1).min()
        e=e if tr(e[0])<tr(e[1]) else e[::-1]
        if d_=='foot.R' and i!='FJ1413':e=[heel(),max(ends(i),key=lambda q:q[1])]
        D[k,i]=np.linalg.norm(ap(A_.S[d_],e[0])-ap(A_.S[p_],e[1]))
up=lambda k,i:100*(D[k,i]/D['stand',i]-1)
for k,i in(('neckside','FJ1532'),('neckside','FJ1521'),('neckfwd','FJ1538'),('twist','FJ1536'),('pec','FJ1464'),('cross','FJ1513'),('fig4','FJ1428'),('ham','FJ1435'),('ham','FJ1436'),('ham','FJ1395'),('calf','FJ1394'),('calf','FJ1437'),('calfbent','FJ1437')):ok(k,PN[i]['name'][:31]+' +',up(k,i),2,90,'%')
# these wrap round a joint, where a straight line is wrong, so they are measured along the mesh
for k,i in(('quad','FJ1433'),('quad','FJ1442'),('cross','FJ1500'),('kneechest','FJ1418'),('lunge','FJ1431'),('lunge','FJ1433'),('plantar','FJ1413')):ok(k,PN[i]['name'][:28]+' path +',100*(ln[k][i]/ln['stand'][i]-1),2,90,'%')
ok('calfbent','gastrocnemius shorter than calf by',up('calf','FJ1394')-up('calfbent','FJ1394'),.5,30,'%')
print('ALL PASS' if all(R) else f'{R.count(False)} FAILED',len(R));sys.exit(0 if all(R) else 1)
