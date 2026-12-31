"""Phase 3 pose checks on posed skin and bones. python zatlas.py check_legs.py [bad] ; bad = everything replaced by standing and must fail"""
import sys;sys.path[:0]=['/tmp/b','/tmp/sc']
import poses3
from poses import *
from ren import CUR
BAD='bad' in sys.argv;S=Skin();A=Anat();R=[]
used=np.zeros(len(S.V),bool);used[list({a for i,f in enumerate(F) if i not in S.hide for a,_ in f})]=1
dom=np.array(S.segs)[S.w.argmax(1)]
def ok(k,t,v,lo,hi,u='mm'):
    g=lo<=v<=hi;R.append(g);print('PASS' if g else 'FAIL',f'{k:10} {t:40} {v:7.1f}{u} [{lo},{hi}]')
def kab(P,Q):
    p,q=P.mean(0),Q.mean(0);u,s,vt=np.linalg.svd((P-p).T@(Q-q));d=np.sign(np.linalg.det(vt.T@u.T));return vt.T@np.diag([1,1,d])@u.T
bone=lambda rx:[i for i in A.bones if re.search(rx,PN[i]['name'].lower())][0]
sd='right'
B=dict(pel=bone('right hip bone'),thR=bone('right femur'),shR=bone('right tibia'),taR=bone('right calcaneus'),thL=bone('left femur'),shL=bone('left tibia'),toe=[i for i,g in A.bones.items() if g=='toes.R'][0])
rg=lambda *g:used&np.isin(dom,g)
palm=lambda s:rg(f'hand.{s}',*[f'f{f}-{j}.{s}' for f in '2345' for j in '123'])
def gap(V,a,b):
    d=cKDTree(V[b]).query(V[a])[0];return 1000*d.min()
def near(V,a,b,r=.012):return int((cKDTree(V[b]).query(V[a])[0]<r).sum())
sv={};bl={};jt={}
for k in ['addx','hipir','butterfly','sidelunge','itb','calftoe','shin','invert']:
    kk='stand' if BAD else k;build(kk,S);sv[k]=S.verts(CUR.get(kk));jt[k]=({q:v.copy() for q,v in S.pos.items()});build(kk,A);bl[k]={q:kab(A.P[i],A.verts(i)) for q,i in B.items()}
rel=lambda k,a,b:bl[k][a].T@bl[k][b]
ax=lambda s:n(A.J[f'knee.{s}']-A.J[f'hip.{s}'])
def hip(k,s):
    d=rel(k,'pel','th'+s)@ax(s);g=1 if s=='L' else -1;o=ax(s);return math.degrees(math.atan2(d[2],-d[1])-math.atan2(o[2],-o[1])),math.degrees(math.asin(np.clip(g*d[0],-1,1))-math.asin(g*o[0])) # flexion, abduction
def rotn(k):# femur internal rotation about own axis
    M=rel(k,'pel','thR');a=ax('R');b=M@a;x=np.array([1.,0,0]);T=Ro.align_vectors([b],[a])[0].as_matrix();return math.degrees(math.acos(np.clip(np.trace(T.T@M)/2-.5,-1,1)))*np.sign(((T@x).__matmul__(0) if 0 else np.cross(T@x,M@x)@b))
knee=lambda k,s:math.degrees(math.acos(np.clip(bl[k]['th'+s]@ax(s)@(bl[k]['sh'+s]@n(A.J['ankle.'+s]-A.J['knee.'+s])),-1,1)))
fl=lambda k,*g:1000*(sv[k][rg(*g)][:,1].min())
f=lambda s:(f'foot.{s}',f'toes.{s}')
k='addx';V=sv[k];h=hip(k,'R');ok(k,'hip flexion',h[0],70,125,'°');ok(k,'hip adduction',-h[1],12,50,'°');ok(k,'left hand to right leg',gap(V,palm('L'),rg('thigh.R','shank.R')),0,10);ok(k,'right hand to right leg',gap(V,palm('R'),rg('thigh.R','shank.R')),0,10);ok(k,'left foot on floor',fl(k,*f('L'))-1000*V[used][:,1].min(),0,12)
k='hipir';V=sv[k];ok(k,'hip flexion',hip(k,'R')[0],30,70,'°');ok(k,'right femur turned in',abs(rotn(k)),22,60,'°');ok(k,'right knee inside right ankle',1000*(jt[k]['knee.R'][0]-jt[k]['ankle.R'][0]),60,300)
for s in 'LR':ok(k,f'foot {s} on floor',fl(k,*f(s))-1000*V[used][:,1].min(),0,15)
k='butterfly';V=sv[k];ok(k,'soles together',gap(V,rg(*f('L')),rg(*f('R'))),0,8);ok(k,'hip abduction',hip(k,'R')[1],30,70,'°')
for s in 'LR':ok(k,f'hand {s} on foot',gap(V,palm(s),rg(*f(s),f'shank.{s}')),0,10)
k='sidelunge';V=sv[k];ok(k,'right knee straight',knee(k,'R'),0,12,'°');ok(k,'left knee bent',knee(k,'L'),30,100,'°');ok(k,'right hip abduction',hip(k,'R')[1],25,60,'°');ok(k,'feet level',abs(fl(k,*f('L'))-fl(k,*f('R'))),0,12)
for s in 'LR':ok(k,f'hand {s} on thigh',gap(V,palm(s),rg(f'thigh.{s}',f'shank.{s}')),0,10)
k='itb';V=sv[k];ok(k,'right hip adduction',-hip(k,'R')[1],14,40,'°');ok(k,'right hip extension',-hip(k,'R')[0],3,25,'°');ok(k,'feet level',abs(fl(k,*f('L'))-fl(k,*f('R'))),0,12);ok(k,'right foot left of left foot',1000*(jt[k]['ankle.R'][0]-jt[k]['ankle.L'][0]),50,250);ok(k,'feet do not overlap',gap(V,rg(*f('L'),'shank.L'),rg(*f('R'),'shank.R')),1,200)
k='calftoe';t=rel(k,'taR','toe');ok(k,'toes bent up',math.degrees(Ro.from_matrix(t).magnitude()),30,60,'°');q=rel(k,'shR','taR');ok(k,'ankle bent up',-math.degrees(Ro.from_matrix(q).as_rotvec()[0]),12,45,'°')
k='shin';q=rel(k,'shR','taR');ok(k,'ankle pointed',math.degrees(Ro.from_matrix(q).as_rotvec()[0]),25,65,'°');ok(k,'right knee bent',knee(k,'R'),40,110,'°')
k='invert';V=sv[k];q=rel(k,'shR','taR');w=np.degrees(Ro.from_matrix(q).as_rotvec());ok(k,'heel turned in (inversion)',abs(w[2]),18,45,'°');ok(k,'right hand on right foot',gap(V,palm('R'),rg(*f('R'))),0,8)
print(('ALL PASS' if all(R) else f'{R.count(False)} FAILED'),len(R))
