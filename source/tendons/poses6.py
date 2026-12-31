"""Loading exercises for phase 7: heel raise, wall sit, bridge, wrist hold."""
import poses5,poses as Q
from poses import *
P0=Q.P
def P6(k,m):
    sc=m.L('hip','knee','R')/.4
    if k=='heelup':
        a=math.radians(36)
        def ft(s):
            g=1 if s=='L' else -1;return lambda m:m.foot(s,(.08*g,-math.sin(a),math.cos(a)),(0,math.cos(a),math.sin(a)),34)
        def h(s):
            g=1 if s=='L' else -1;return lambda m:(m.reach('arm',s,m.pos['shoulder.'+s]+np.array([.02*g,-.12,.42*sc]),(g*.5,-1,0)),m.hand(s,(0,.97,.2),(0,.2,-1)))
        return dict(limbs=[LEGDN('L'),LEGDN('R'),ft('L'),ft('R'),h('L'),h('R')])
    if k=='wallsit':
        def l(s):
            g=1 if s=='L' else -1;return lambda m:(m.limb('leg',s,(g*.10,-.62,.78),(0,-1,.0)),m.foot(s,(.1*g,0,1),Y))
        def a(s):
            g=1 if s=='L' else -1;return lambda m:(m.limb('arm',s,(g*.10,-1,.10),(-g*.03,-.62,.78)),m.hand(s,(0,-.55,.83),(0,.83,.55)))
        return dict(limbs=[l('L'),l('R'),a('L'),a('R')])
    if k=='bridge':
        def l(s):
            g=1 if s=='L' else -1;return lambda m:(m.reach('leg',s,m.pos['hip.'+s]+np.array([g*.02,-.150,.40*sc]),(0,1,.3)),m.foot(s,(.06*g,0,1),Y))
        def a(s):
            g=1 if s=='L' else -1;return lambda m:(m.limb('arm',s,(g*.30,-.125,1),(g*.05,-.05,1)),m.hand(s,(0,-.02,1),(0,1,0)))
        return dict(root=rv((-111,0,0)),tho=(8,0,0),neck=(16,0,0),limbs=[l('L'),l('R'),a('L'),a('R')])
    if k=='wrhold':
        def r(m):
            m.limb('arm','R',(-.06,-1,.0),(.10,.0,1),axis=(-1,0,0));f=n(m.pos['wrist.R']-m.pos['elbow.R']);m.hand('R',n(f+np.array([0,.25,0])),(0,1.,-.25))
        def l(m):
            w=m.pos['wrist.R'];m.reach('arm','L',w+np.array([.075,.075,.035]),(1,-.6,-.2));m.hand('L',(-1,-.12,.25),(0,1,.1))
        return dict(limbs=[LEGDN('L'),LEGDN('R'),r,l])
    return P0(k,m)
Q.P=P6
CUR6={'heelup':dict(L=(0,0,0),R=(0,0,0)),'wallsit':dict(L=(8,10,5),R=(8,10,5)),'bridge':dict(L=(2,2,2),R=(2,2,2)),'wrhold':dict(L=(18,20,10),R=(6,8,5))}
CAM6={'heelup':((-1,.08,.25),(0,-.06,.08),1.95,.62),'wallsit':((-1,.10,.45),(0,-.02,.15),1.7,.75),'bridge':((-1,.25,.35),(0,-.02,.02),.95,1.75),'wrhold':((-.75,.40,.9),(-.10,.16,.20),.55,1.1)}
