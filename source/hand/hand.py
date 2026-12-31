"""Hand-pose layer on top of arm.py/pan.py: absolute finger angles for the skin model AND the BodyParts3D anatomy."""
import sys;sys.path.insert(0,'/tmp/sc')
from pan import *
import arm as AM
from scipy.spatial import cKDTree
UP=np.array([[0,1,0],[0,0,1],[1,0,0]],float)   # fingers up, radial -> +X, dorsal -> +Y, palm faces -Y
FI='2345'
def sgn(a,b,ax):  # signed angle a->b about ax, deg
    a=n(a-ax*(a@ax));b=n(b-ax*(b@ax));return math.degrees(math.atan2(np.cross(a,b)@ax,a@b))
# ---------- skin: joint chain incl. tails
def chain(verts_fn):return None
def skinrest():
    s='.R';wr=head('wrist'+s);out={}
    fd=n(head('finger3-1'+s)-wr);lat=head('finger2-1'+s)-head('finger5-1'+s);lat=n(lat-fd*(lat@fd));dors=np.cross(fd,lat)
    tip=head('finger3-3'+s,'tail')-head('finger3-1'+s)
    if tip@dors>0:dors=-dors
    for f in FI:
        pts=[head(f'finger{f}-{j}'+s) for j in '123']+[head(f'finger{f}-3'+s,'tail')]
        mc=n(pts[0]-wr);seg=[mc]+[n(b-a) for a,b in zip(pts,pts[1:])]
        t=seg[1];ax=n(np.cross(dors,t))
        if (rot(ax,1)@t)@dors>0:ax=-ax
        mcf=n(fd) # palm plane direction as 0 for MCP
        a=[sgn(mcf,seg[1],ax),sgn(seg[1],seg[2],ax),sgn(seg[2],seg[3],ax)];out[f]=a
    return out
SR=skinrest()
def curlfor(ab):
    """absolute flexion (mcp,pip,dip) per finger -> deltas for arm()"""
    return {f:tuple(x-r for x,r in zip(ab.get(f,ab.get('all')),SR[f])) for f in FI}
def skinpose(ext=0,rad=0,ab=None,thumb=(0,0,0,0),spread=None,straight=0):
    d=dict(ext=ext,rad=rad,curl=curlfor(ab or {'all':(5,5,3)}),thumb=thumb,spread=spread or {})
    if straight:d['straight']=straight
    return d
# ---------- anatomy
PH={'2':('FJ3352','FJ3322','FJ3303','FJ3193'),'3':('FJ3354','FJ3325','FJ3306','FJ3196'),'4':('FJ3356','FJ3326','FJ3292','FJ3197'),'5':('FJ3358','FJ3323','FJ3304','FJ3194'),'1':('FJ3350','FJ3327','FJ3198')}
R0={i:bpverts(i,0,0)[0] for i in BONES}
def ends(i):
    v=R0[i];c=v.mean(0);u=np.linalg.svd(v-c,full_matrices=False)[2][0]
    if u[0]<0:u=-u
    s=(v-c)@u;return v[s<np.quantile(s,.06)].mean(0),v[s>np.quantile(s,.94)].mean(0)
EN={i:ends(i) for f in PH for i in PH[f]}
JC={f:[(EN[a][1]+EN[b][0])/2 for a,b in zip(PH[f],PH[f][1:])]+[EN[PH[f][-1]][1]] for f in PH}
CMC=EN['FJ3350'][0]
Zd=np.array([0,0,1.])
def bprest():
    o={};axs={}
    for f in FI:
        p=JC[f];seg=[n(b-a) for a,b in zip(p,p[1:])];ax=n(np.cross(Zd,seg[0]))
        if (rot(ax,1)@seg[0])@Zd>0:ax=-ax
        o[f]=[sgn(np.array([1.,0,0]),seg[0],ax),sgn(seg[0],seg[1],ax),sgn(seg[1],seg[2],ax)];axs[f]=ax
    return o,axs
BR,BAX=bprest()
def about(R,c):
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=c-R@c;return M
def bpbones(ab,thumb=(0,0,0,0)):
    M={i:np.eye(4) for i in BONES}
    for f in FI:
        t=ab.get(f,ab.get('all'));m=np.eye(4)
        for k,b in enumerate(PH[f][1:]):
            m=m@about(rot(BAX[f],t[k]-BR[f][k]),JC[f][k]);M[b]=m
    q=rot(np.array([1.,0,0]),thumb[0]);q=q if (rot(np.array([1.,0,0]),1)@np.array([0,1.,0]))[2]<0 else q.T
    m=about(q@rot(Zd,thumb[1]),CMC);M['FJ3350']=m
    seg=n(JC['1'][1]-JC['1'][0]);ax=n(np.cross(seg,np.array([0,-1.,0])))
    for k,b in enumerate(PH['1'][1:]):
        m=m@about(rot(ax,thumb[2+k]),JC['1'][k]);M[b]=m
    return M
_K=None
def weights(v,sig=.035):
    global _K
    if _K is None:_K={i:cKDTree(R0[i]) for i in BONES if i not in('FJ3349','FJ3391')}
    ks=list(_K);D=np.stack([_K[i].query(v)[0] for i in ks],1);m=D.min(1,keepdims=True)
    w=np.exp(-((D-m)/sig)**2);w[w<.01]=0;return ks,w/w.sum(1,keepdims=True)
W0={}
def bpv(i,ext,rad,ab,thumb):
    """fingers/thumb first in rest space, then the wrist bend of pan.bpverts"""
    v,f=part(PN[i]);M=bpbones(ab,thumb);r=bpverts(i,0,0)[0]
    if i in BONES:q=(M[i][:3,:3]@r.T).T+M[i][:3,3]
    else:
        if i not in W0:W0[i]=weights(r)
        ks,w=W0[i];h=np.c_[r,np.ones(len(r))];S=np.stack([M[k] for k in ks]);q=np.einsum('nk,kij,nj->ni',w,S,h)[:,:3]
    # wrist bend (same smooth curve as pan.py, from neutral)
    t=smooth(r[:,0],-.22,.12)
    if i in('FJ3349','FJ3391'):t[:]=0
    elif i in BONES:t[:]=1
    Rk=lambda k:rot(np.array([0,-1.,0]),ext*k)@rot(Zd,rad*k)
    ksn=np.linspace(0,1,21);Q=np.stack([q@Rk(k).T for k in ksn]);j=np.clip((t*20).astype(int),0,19);a=(t*20-j)[:,None];ix=np.arange(len(q))
    return Q[j,ix]*(1-a)+Q[j+1,ix]*a,f
def anat(T,ext,rad,ab,thumb,hl,hide=()):
    M={k:bpmat(c) for k,c in COL.items()}
    for i in BONES+MUS:
        if i in hide:continue
        v,f=bpv(i,ext,rad,ab,thumb);v=(T[:3,:3]@v.T).T+T[:3,3]
        me=bpy.data.meshes.new(i);me.from_pydata(v.tolist(),[],f.tolist());me.materials.append(M[hl.get(i,'b' if i in BONES else 'm')])
        for p in me.polygons:p.use_smooth=True
        o=bpy.data.objects.new(i,me);bpy.context.collection.objects.link(o)
# ---------- pads (skin) for contact targets
def _rest():
    P,fc,rest,fl,J,_=arm('R',{});return P,fc
def padidx():
    from scipy.spatial import cKDTree as K
    wr=head('wrist.R');P=V0;out={}
    P0,fc=_rest();use=np.array(sorted({a for f in fc for a,_ in f}))
    for f in '12345':
        t=head(f'finger{f}-3.R','tail');h0=head(f'finger{f}-3.R');c=t*.7+h0*.3
        d=np.linalg.norm(V0[use]-c,axis=1);near=use[d<np.sort(d)[60]]
        out[f]=near
    return out
PAD=padidx()
def norms(P,fc):
    N=np.zeros_like(P)
    for f in fc:
        i=[a for a,_ in f];m=np.cross(P[i[1]]-P[i[0]],P[i[2]]-P[i[0]]);N[i]+=m
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
# ---------- thumb of the anatomy follows the skin thumb's segment directions (hand frame, wrist neutral)
def align(a,b):
    a=n(a);b=n(b);v=np.cross(a,b);s=np.linalg.norm(v);return np.eye(3) if s<1e-6 else rot(v/s,math.degrees(math.atan2(s,a@b)))
def thumbdirs(ab,th):
    P,fc,rest,fl,J,_=arm('R',skinpose(ab=ab,thumb=th));tip=P[PAD['1']].mean(0)
    p=[np.array([.12,.2,-.05]),J['finger1-2.R'],J['finger1-3.R'],tip];return np.stack([n(b-a) for a,b in zip(p,p[1:])])
_bb=bpbones
def bpbones(ab,thumb=(0,0,0,0)):
    if np.ndim(thumb)<2:return _bb(ab,thumb)
    M=_bb(ab);p=[CMC]+JC['1'];m=np.eye(4)
    for k,b in enumerate(PH['1']):
        cur=m[:3,:3]@n(p[k+1]-p[k]);c=(m@np.r_[p[k],1])[:3];m=about(align(cur,thumb[k]),c)@m;M[b]=m
    return M
