import poses3,json,sys
from poses3 import *
from legmus import *
a=Anat();R={};no=[]
PART=sys.argv[1] if len(sys.argv)>1 else ''
KS=['stand','kneechest','fig4','addx','hipir','lunge','quad','ham','butterfly','sidelunge','itb','calf','calfbent','calftoe','shin','invert','plantar']
bs={}
for i,g in a.bones.items():
    if not g.endswith('.L'):bs.setdefault('L' if g[0]=='L' and g[1:].isdigit() else g.split('.')[0],[]).append(a.P[i])
bt={g:cKDTree(np.concatenate(v)) for g,v in bs.items()};E={}
for k,(rx,p,d,mode) in LM.items():
    I=ids(PN,a.mus,rx)
    if not I:no.append(k);continue
    E[k]=[]
    for i in I:
        v=a.P[i];dp=bt[p].query(v)[0];dd=bt[d].query(v)[0] if d in bt else dp*0
        if mode=='heel':
            hl=[j for j,g in a.bones.items() if g=='foot.R' and 'calcaneus' in PN[j]['name'].lower()][0];w=a.P[hl];c=np.where((w[:,2]<np.quantile(w[:,2],.12)))[0];E[k].append((i,np.where(v[:,1]>np.quantile(v[:,1],.93))[0],(hl,c)));continue
        if mode=='line':
            if k=='tfl':
                it=[j for j in a.mus if 'right' in PN[j]['name'].lower() and 'iliotibial tract' in PN[j]['name'].lower()][0];w=a.P[it];E[k].append((i,np.where(v[:,1]>np.quantile(v[:,1],.93))[0],(it,np.where(w[:,1]<np.quantile(w[:,1],.05))[0])));continue
            q=lambda x:np.where(x<max(.004,np.quantile(x,.06)))[0];o,n_=q(dp),q(dd);E[k].append((i,o,n_))
        else:E[k].append((i,None,None))
def L_(k):
    s=0
    for i,o,n_ in E[k]:
        if o is None:s+=a.length(i,18)
        else:
            v=a.verts(i);w,c=(a.verts(n_[0]),n_[1]) if isinstance(n_,tuple) else (v,n_);s+=np.linalg.norm(v[o].mean(0)-w[c].mean(0))
    return s/len(E[k])
for q in KS:
    Q.build(q,a) if hasattr(Q,'build') else build(q,a)
    for k in E:R.setdefault(k,{})[q]=L_(k)
print('missing',no)
for k in R:
    b=R[k]['stand'];R[k]={q:round(100*(x/b-1),1) for q,x in R[k].items()};R[k]['mm']=round(b*1e3);t=sorted(((x,q) for q,x in R[k].items() if q not in('stand','mm')),reverse=True)[:5];print(('ok  ' if REC[k] and R[k][REC[k]]>=1.5 else 'LOW '),f'{k:9}',R[k]['mm'],REC[k],R[k].get(REC[k]),[(q,float(x)) for x,q in t[:4]])
json.dump(R,open('legmeas.json','w'))
