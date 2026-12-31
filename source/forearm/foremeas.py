import sys,json;sys.path[:0]=['/tmp/b','/tmp/sc']
import poses5
from poses import *
from foremus import *
a=Anat();KS=['stand','sup','pron','tri','bic'];bs={}
for i,g in a.bones.items():bs.setdefault(g,[]).append(a.P[i])
bt={g:cKDTree(np.concatenate(v)) for g,v in bs.items()};q_=lambda x:np.where(x<max(.003,np.quantile(x,.08)))[0];O={}
for k in('pt','pq','br','sup_'):
    _,p,d,_m=LM[k];r={}
    for q in KS:
        build(q,a);L=[]
        for i in ids(PN,a.mus,LM[k][0]):
            P=a.P[i];o,e=q_(bt[p].query(P)[0]),q_(bt[d].query(P)[0]);f=lambda s,x:(a.S[s][:3,:3]@x.T).T+a.S[s][:3,3]
            # ends ride with their own bones
            L.append(np.linalg.norm(f(p,P[o]).mean(0)-f(d,P[e]).mean(0)) if k!='pq' else np.linalg.norm(f(p,P[o]).mean(0)-f(d,P[e]).mean(0)))
        r[q]=np.array(L)
    # mid position = halfway between palm up and palm down
    O[k]={q:[round(float(x),1) for x in 100*(r[q]/r['stand']-1)] for q in KS[1:]};O[k]['sup-pron']=[round(float(x),1) for x in 100*(r['sup']/r['pron']-1)];print(k,1000*r['stand'],O[k])
json.dump(O,open('foremeas.json','w'))
