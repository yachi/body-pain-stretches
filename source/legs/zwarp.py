"""Warp BodyParts3D onto the Z-Anatomy skeleton using bone surface pairs; tested on muscles both models have."""
import runpy,io,contextlib,numpy as np,pickle,sys
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path('zfit.py')
from scipy.spatial import cKDTree as T;from scipy.interpolate import RBFInterpolator as I
R,s,t=g['R'],g['s'],g['t'];BF=pickle.load(open('/tmp/za/bonefit.pkl','rb'));src=[];dst=[];rng=np.random.default_rng(0)
for (k,_,v,z),o in zip(g['bones'],BF):
    if 'tract' in k[0]:continue
    b=z@(s*R).T+t;ext=np.ptp(v,0).max();n=int(np.clip(ext*150,8,60));i=rng.choice(len(v),min(n*20,len(v)),False)
    p=[i[0]];d=np.linalg.norm(v[i]-v[p[0]],axis=1)
    for _ in range(min(n,len(i))-1):j=d.argmax();p.append(i[j]);d=np.minimum(d,np.linalg.norm(v[i]-v[i[j]],axis=1))
    q=v[p]@o[5].T+o[6];dd,j=T(b).query(q);w=dd<.012;src.append(v[p][w]);dst.append(b[j][w])
src=np.concatenate(src);dst=np.concatenate(dst);u=np.unique(src.round(4),axis=0,return_index=True)[1];src,dst=src[u],dst[u]
f=I(src,dst-src,neighbors=60,smoothing=1e-6,kernel='linear');pickle.dump((src,dst,R,s,t),open('/tmp/za/warp.pkl','wb'));print('pairs',len(src))
if __name__=='__main__':
    B=[];A_=[];N=[]
    for k,sy,v,z in g['M']:
        if sy!='muscular' or k[1]=='l':continue
        z=z@(s*R).T+t;v=v[::max(1,len(v)//400)];tr=T(z[::max(1,len(z)//6000)]);B.append(np.median(tr.query(v)[0])*1e3);A_.append(np.median(tr.query(v+f(v))[0])*1e3);N.append(k[0])
    B=np.array(B);A_=np.array(A_);print('muscles',len(N),'before',np.median(B).round(2),'after',np.median(A_).round(2),'improved',(A_<B).mean().round(2),'after<3mm',(A_<3).mean().round(2))
    print([(N[i],round(B[i],1),round(A_[i],1)) for i in np.argsort(-A_)[:14]])
