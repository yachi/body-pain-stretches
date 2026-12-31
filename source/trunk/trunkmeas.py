import sys,json;sys.path[:0]=['/tmp/b','/tmp/sc']
import poses4
from poses import *
from trunkmus import *
a=Anat();ALL=list(a.mus)+[i for i in getattr(a,'X',{}) if PN[i]['kind']=='muscle' or PN[i]['src']=='drawn']
KS=['stand','neckside','neckfwd','neckrot','levsc','scal','neckext','chin','twist','pec','cross','sidebend','tri','bic','hbb','child','cobra','kneechest']
bs={}
for i,g in a.bones.items():
    if g.endswith('.L'):continue
    bs.setdefault(g,[]).append(a.P[i])
    if re.fullmatch(r'[CTL]\d+',g):bs.setdefault(g[0],[]).append(a.P[i])
bt={g:cKDTree(np.concatenate(v)) for g,v in bs.items()};E={};no=[]
q_=lambda x:np.where(x<max(.004,np.quantile(x,.06)))[0]
def pathlen(i,k=18):
    r=a.P[i];u=np.linalg.svd(r-r.mean(0),full_matrices=False)[2][0];t=(r-r.mean(0))@u;b=np.linspace(t.min(),t.max(),k+1);v=a.verts(i);c=np.array([v[(t>=b[q])&(t<=b[q+1])].mean(0) for q in range(k) if ((t>=b[q])&(t<=b[q+1])).sum()>2]);return np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
for k,(rx,p,d,mode) in LM.items():
    I=ids(PN,ALL,rx)
    if not I:no.append(k);continue
    if mode is None:continue
    E[k]=[(i,mode,q_(bt[p].query(a.P[i])[0]) if p in bt else [],q_(bt[d].query(a.P[i])[0])) for i in I]
def one(i,mode,o,n_):
    if mode=='path':return pathlen(i)
    v=a.verts(i);return np.linalg.norm(v[o].mean(0)-v[n_].mean(0))
R={}
for q in KS:
    build(q,a)
    for k in E:R.setdefault(k,{})[q]=[one(*e) for e in E[k]]
print('missing',no);O={}
for k,r in R.items():
    b=np.array(r['stand']);O[k]={q:[round(100*(x/y-1),1) for x,y in zip(v,b)] for q,v in r.items() if q!='stand'};m={q:float(np.mean(v)) for q,v in O[k].items()};t=sorted(m.items(),key=lambda z:-z[1])[:6]
    print(f'{k:6}{len(b):2} {1000*b.mean():5.0f}',' '.join(f'{q}:{v:.1f}' for q,v in t))
json.dump({'names':{k:[PN[e[0]]['name'] for e in E[k]] for k in E},'R':O},open('trunkmeas.json','w'),default=float)
