"""Jaw + tongue: move the lower jaw in the model and measure the chewing muscles. python jaw.py [bad]"""
import sys,pickle,json,re,numpy as np;sys.path.insert(0,'/tmp/b')
from scipy.spatial import cKDTree as KD
M=pickle.load(open('/tmp/za/merged.pkl','rb'))
def rot(ax,deg):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);t=np.radians(deg);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
md=np.asarray(M['Mandible']['v'],float);top=lambda s:md[(np.sign(md[:,0])==s)&(md[:,2]<np.quantile(md[:,2],.12))]
def cond(s):q=top(s);h=q[q[:,1]>q[:,1].max()-.006];return h.mean(0)
CR,CL=cond(-1),cond(1)
def opened(deg=26.5,fwd=.011,down=.006):
    c=(CR+CL)/2;R=rot([1,0,0],deg);t=np.array([0,-down,fwd]);return lambda v:(np.asarray(v,float)-c)@R.T+c+t
def side(deg=8,fwd=.009):# chin to the person's right: left condyle slides forward, right one spins
    R=rot([0,1,0],-deg);return lambda v:(np.asarray(v,float)-CR)@R.T+CR+np.array([0,0,0])
SKULL=np.concatenate([M[k]['v'] for k in M if M[k]['kind']=='bone' and re.search('Temporal bone|Sphenoid|Parietal|Frontal bone|Zygomatic|Maxilla|Occipital|Palatine',k)])
ks,kj=KD(SKULL),KD(np.concatenate([md]))
def wt(v):
    a=ks.query(v)[0];b=kj.query(v)[0];w=a/(a+b+1e-9);return np.clip((w-.12)/.76,0,1)
def bend(v,T):v=np.asarray(v,float);w=wt(v)[:,None];w=w*w*(3-2*w);return v*(1-w)+T(v)*w
MUS={'mas':('part of masseter.r',),'tem':('Temporalis muscle.r',),'mpt':('Medial pterygoid muscle.r',),'lpt':('head of lateral pterygoid muscle.r',)}
def length(k,T):
    v=np.concatenate([M[q]['v'] for q in M if any(q.endswith(s) for s in MUS[k])]);a=ks.query(v)[0];b=kj.query(v)[0]
    r=b/(a+b+1e-9);O=v[r>np.quantile(r,.85)];I=v[r<np.quantile(r,.15)]
    return np.linalg.norm(T(I).mean(0)-O.mean(0)),np.linalg.norm(I.mean(0)-O.mean(0))
def teeth(T):
    u=np.concatenate([M[k]['v'] for k in M if re.search('(?i)^upper .*central incisor|upper medial incisor',k)]);l=np.concatenate([M[k]['v'] for k in M if re.search('(?i)^lower .*central incisor|lower medial incisor',k)]);l=T(l);return u[u[:,1].argmin()],l[l[:,1].argmax()]
if __name__=='__main__':
    bad='bad' in sys.argv;To=opened(-10,.0,.0) if bad else opened();Ts=side(-8) if bad else side();res={};ok=0;fails=0
    def chk(n,c):
        global ok,fails;print('PASS' if c else 'FAIL',n);ok+=c;fails+=not c
    for k in MUS:
        a,b0=length(k,To);c,_=length(k,Ts);res[k]={'open':100*(a/b0-1),'side':100*(c/b0-1)};print(k,'%.0f mm'%(1000*b0),res[k])
    u,l=teeth(To);u0,l0=teeth(lambda v:v);gap=(u-l)[1]-(u0-l0)[1];print('gap mm',gap*1000)
    chk('mouth opens 35-50 mm',.035<gap<.05);[chk(k+' longer on opening',res[k]['open']>5) for k in('mas','tem','mpt')];chk('right lateral pterygoid longer when chin goes right',res['lpt']['side']>1.5)
    u,l=teeth(Ts);chk('chin moves 7-14 mm to the right',-.014<(l-l0)[0]<-.007)
    chk('jaw does not cut the skull',np.sum(ks.query(To(md))[0]<.0003)<30)
    print('ALL PASS' if not fails else f'{fails} FAILED',ok)
    if not bad:json.dump(res,open('/tmp/b/jawmeas.json','w'))
