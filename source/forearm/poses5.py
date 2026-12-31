"""Forearm turning stretches for phase 5: elbow bent at the side, palm up / palm down."""
import poses4,poses as Q
from poses import *
P0=Q.P
def P5(k,m):
    if k in('sup','pron'):
        g=-1 if k=='sup' else 1
        def r(m):
            m.limb('arm','R',(-.06,-1,.0),(-.03,-.05,1),axis=(-1,0,0));f=n(m.pos['wrist.R']-m.pos['elbow.R']);m.hand('R',f,(0,g*1.,0))
        return dict(limbs=[LEGDN('L'),LEGDN('R'),ARMDN('L'),r])
    return P0(k,m)
Q.P=P5
CUR5={k:dict(L=(18,22,12),R=(4,5,3)) for k in('sup','pron')}
CAM5={k:((-1,.38,.62),(-.12,.23,.12),.72,1.0) for k in('sup','pron')}
# Forearm muscles between ulna and radius: blend the turning ANGLE, not the matrices, so they wrap round instead of collapsing.
import body
_v=body.Anat.verts
def fverts(m,i):
    if i in m.bones or i not in m.w:return _v(m,i)
    sg=list(m.seg);w=m.w[i]
    for s in 'RL':
        a,b,u=(sg.index(q+'.'+s) for q in('larm','radius','uarm'))
        if w[:,b].sum()<.05*len(w):continue
        L=m.S['larm.'+s];q=m.pos['elbow.'+s];ax=n(m.pos['wrist.'+s]-q);r=Ro.from_matrix(m.S['radius.'+s][:3,:3]@L[:3,:3].T).as_quat();tw=(2*math.degrees(math.atan2(r[:3]@ax,r[3]))+180)%360-180
        if abs(tw)<1:continue
        w=w.copy()
        if 'supinator' in PN[i]['name'].lower():w[:,a]+=w[:,u];w[:,u]=0
        t=w[:,b]/np.maximum(w[:,a]+w[:,b],1e-9);g=w[:,a]+w[:,b];h=np.c_[m.P[i],np.ones(len(m.P[i]))];S=np.stack([m.S[k] for k in sg]);w0=w.copy();w0[:,[a,b]]=0
        o=np.einsum('nk,kij,nj->ni',w0,S,h)[:,:3];y=(h@L.T)[:,:3]-q;th=np.radians(tw*t)[:,None];c,z=np.cos(th),np.sin(th)
        return o+g[:,None]*(y*c+np.cross(ax,y)*z+(y@ax)[:,None]*ax*(1-c)+q)
    return _v(m,i)
body.Anat.verts=fverts
