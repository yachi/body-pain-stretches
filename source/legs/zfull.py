"""Adds everything the phase 1 posing skipped: patella tracking, fascia, tendon sheaths, face, front of neck, hand-drawn muscles.
Use with zatlas.py; FULL=1 in the environment."""
import os,re,pickle,numpy as np
from scipy.spatial import cKDTree as T;from scipy.optimize import least_squares
def surf(v,f,top,N=40000):
    """signed distance to a bone surface, from points spread over its triangles"""
    f=np.asarray(f);f=f[v[f][:,:,1].min(1)<top];a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];nn=np.cross(b-a,c-a);ar=np.linalg.norm(nn,axis=1);r=np.random.default_rng(0);j=r.choice(len(f),N,p=ar/ar.sum());u=r.random((N,2));u[u.sum(1)>1]=1-u[u.sum(1)>1]
    p=a[j]+(b-a)[j]*u[:,:1]+(c-a)[j]*u[:,1:];nn=nn[j]/ar[j][:,None];t=T(p)
    if ((p-p.mean(0))*nn).sum()<0:nn=-nn
    def sd(q):
        d,k=t.query(q,k=5);s=np.sign(((q[:,None]-p[k])*nn[k]).sum(2).sum(1));return d[:,0]*s
    return sd
def install(B):
    Anat=B.Anat;i0=Anat.__init__;s0=Model_solve=Anat.solve;Y=B.Y
    M=pickle.load(open('/tmp/za/merged.pkl','rb'))
    if os.path.exists('/tmp/za/drawn.pkl'):M.update(pickle.load(open('/tmp/za/drawn.pkl','rb')))
    def init(m):
        i0(m);used={i for i in m.P};names={i:B.PN[i]['name'] for i in used};g=lambda i:m.P[i]
        # patella: contact with the femur, constant patellar ligament length
        m.pt={}
        for s in 'LR':
            pa=[g(i) for i,k in m.bones.items() if k=='patella.'+s][0];fe=[g(i) for i,k in m.bones.items() if k=='thigh.'+s][0];c=pa.mean(0);ap_=pa[pa[:,1]<pa[:,1].min()+.006].mean(0)
            ti=[g(i) for i,k in m.bones.items() if k=='shank.'+s and 'tibia' in names[i].lower()][0]
            q=ti[(ti[:,1]>ti[:,1].max()-.054)&(ti[:,1]<ti[:,1].max()-.040)];tub=q[q[:,2]>q[:,2].max()-.004].mean(0) # tibial tuberosity, under its bursa
            fd=fe[fe[:,1]<fe[:,1].min()+.12];back=pa[pa[:,2]<np.quantile(pa[:,2],.35)];sd=surf(fe,m.F[[i for i,k in m.bones.items() if k=='thigh.'+s][0]],fe[:,1].min()+.12);m.pt[s]=(c,ap_,tub,sd,pa,np.quantile(sd(pa),.04),np.linalg.norm(ap_-tub))
        # extra parts
        own={B.PN[i]['name'].lower() for i in m.P};m.X={};bone=T(np.concatenate([g(i) for i in m.bones]));bs=np.concatenate([[m.seg.index(k)]*len(g(i)) for i,k in m.bones.items()])
        mv=np.concatenate([g(i) for i in m.mus]);mw=np.concatenate([m.w[i] for i in m.mus]);sx=np.sign(mv[:,0]);mt={1:np.where(mv[:,0]>-.004)[0],-1:np.where(mv[:,0]<.004)[0]};tr={k:T(mv[v]) for k,v in mt.items()}
        neck=['C7','C6','C5','C4','C3','C2','C1','H'];ny=np.array([m.J[k][1] for k in neck]);have=[tuple(np.round(g(i).mean(0),4)) for i in m.P];have=set(have);H=m.seg.index('H');n=len(m.seg)
        for k,o in M.items():
            v=o['v'].astype(float)
            if not len(o['f']) or tuple(np.round(v.mean(0),4)) in have or k=='Diaphragm' or o['kind']=='joint' and not re.search('(?i)^patellar lig|retinac|disc|costal|linea alba|inguinal|inteross|sacro(tub|spin)',k):continue
            w=np.zeros((len(v),n));kd=o['kind']
            if kd in('fascia','tendon','bursa') or re.search('(?i)sheath|septum',k):
                for sg in(1,-1):
                    q=np.where((v[:,0]>=0)==(sg==1))[0]
                    if len(q):
                        d,j=tr[sg].query(v[q],k=12);a=1/(d+.002)**2;a/=a.sum(1,keepdims=True);w[q]=np.einsum('nk,nkc->nc',a,mw[mt[sg][j]])
            elif o['src']=='drawn' and .7<v[:,1].mean()<1.0:w[:,m.seg.index('pelvis')]=1
            elif v[:,1].mean()>1.40 and abs(v[:,0].mean())<.1:
                # head rigid above the mandible's lower edge, neck levels below, chest at the bottom
                y=v[:,1]+.35*np.clip(v[:,2],0,.05)
                D=np.abs(y[:,None]-(ny+.006)[None]);q=np.exp(-(D/.014)**2)+1e-9;q[y>=1.545]=0;q[y>=1.545,-1]=1
                q/=q.sum(1,keepdims=True)
                for a,s_ in enumerate(neck):w[:,m.seg.index(s_)]=q[:,a]
                if o['kind']!='bone' and v[:,1].min()>1.505:w[:]=0;w[:,H]=1
                lo=np.clip((1.45-v[:,1])/.03,0,1)[:,None];t=np.zeros(n);t[m.seg.index('T4')]=1;w=w*(1-lo)+t*lo
            else:
                d,j=bone.query(v,k=20);a=np.exp(-((d-d.min(1,keepdims=True))/.01)**2);a/=a.sum(1,keepdims=True);np.add.at(w,(np.arange(len(v))[:,None],bs[j]),a)
            m.X[k]=1;m.P[k]=v;m.F[k]=np.asarray(o['f']);m.w[k]=w;B.PN[k]=dict(id=k,name=k,system=kd,src=o['src'],kind=kd)
    def solve(m,pose):
        s0(m,pose);S=m.S
        for s in 'LR':
            c,apx,tub,ft,back,gap,L=m.pt[s];th,sh=S['thigh.'+s],S['shank.'+s];R=B.slerp(th[:3,:3],sh[:3,:3],.55);tb=B.ap(sh,tub);inv=np.linalg.inv(th);c0=B.ap(S['patella.'+s],c)
            # move only in the sagittal plane of the thigh
            u,w_=th[:3,:3]@Y,th[:3,:3]@B.Z
            def f(x):
                t=c0+x[0]*u+x[1]*w_;d=np.quantile(ft(B.ap(inv,0*c)+((back-c)@R.T+t)@inv[:3,:3].T),.04);return [np.linalg.norm((apx-c)@R.T+t-tb)-L,d-gap]
            best=min((least_squares(f,[a,b],diff_step=1e-3,x_scale=.01) for a,b in((0,0),(-.03,-.01),(0,.03),(-.04,.02),(-.05,0))),key=lambda r:(round(r.cost,8),-r.x[1]+r.x[0]));t=c0+best.x[0]*u+best.x[1]*w_
            K=np.eye(4);K[:3,:3]=R;K[:3,3]=t-R@c;S['patella.'+s]=K;m.ptres=getattr(m,'ptres',{});m.ptres[s]=np.array(f(best.x))*1e3
        return S
    Anat.__init__=init
    Anat.solve0=s0;Anat.solve=solve
