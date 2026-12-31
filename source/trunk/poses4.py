"""Extra trunk, neck, shoulder and arm stretches for phase 4. x = subject's left, -y rotation = turn right, -z = tilt left."""
import poses3,poses as Q
from poses import *
P0=Q.P
SITA=lambda:[SIT('L'),SIT('R'),ARMDN('L'),ARMDN('R')]
def P4(k,m):
    sc=m.L('hip','knee','R')/.4;as_=m.L('shoulder','elbow','R')+m.L('elbow','wrist','R')
    if k=='neckrot':return dict(neck=(0,62,0),limbs=SITA())
    if k=='levsc':return dict(neck=(34,38,-16),limbs=SITA())
    if k=='scal':return dict(neck=(-16,-22,-30),limbs=SITA())
    if k=='neckext':return dict(neck=(-42,0,0),limbs=SITA())
    if k=='chin':return dict(chin=13,limbs=SITA())
    if k=='sidebend':
        def r(m):T=m.S['T4'][:3,:3];m.limb('arm','R',T@np.array([.06,1,.10]),T@np.array([.50,1,.08]));m.hand('R',T@np.array([.6,1,.05]),T@np.array([-.8,.5,0]))
        def l(m):
            h=m.pos['hip.L'];m.reach('arm','L',h+np.array([.105,-.10,.03]),(1,.1,-.6));m.hand('L',(-.12,-1,.12),(1,-.1,0))
        leg=lambda s:(lambda m:(m.limb('leg',s,(.16 if s=='L' else -.16,-1,0),(.16 if s=='L' else -.16,-1,0),X),m.foot(s,(.15 if s=='L' else -.15,0,1),Y)))
        return dict(root=rv((0,0,3)),lum=(0,0,-17),tho=(0,0,-20),neck=(0,0,-6),clavR=(0,0,-24),scapR=(0,0,-28),limbs=[leg('L'),leg('R'),r,l])
    if k=='tri':
        def r(m):m.limb('arm','R',(-.10,1,.06),(.34,-1,-.86));m.hand('R',(.22,-1,-.06),(0,.05,-1))
        def l(m):e=m.pos['elbow.R'];m.reach('arm','L',e+np.array([.085,.045,-.02]),(.5,1,-.4));m.hand('L',(-1,-.12,.1),(.05,.7,-.7))
        return dict(clavR=(0,0,-26),scapR=(0,0,-30),clavL=(0,0,24),scapL=(0,0,26),limbs=[LEGDN('L'),LEGDN('R'),r,l])
    if k=='bic':
        def a(s):
            g=1 if s=='L' else -1
            def f(m):
                p=m.pos['shoulder.'+s];v=np.array([-p[0]+g*.028,0,0]);r=as_*.992;q=math.sqrt(r*r-v[0]**2);d=np.array([0,-math.cos(math.radians(38)),-math.sin(math.radians(38))]);m.reach('arm',s,p+v+d*q,(g,0,-.3));m.hand(s,(-g*.35,-.75,-.55),(g*.8,.1,-.5))
            return f
        return dict(clavL=(0,12,0),clavR=(0,-12,0),tho=(-6,0,0),limbs=[LEGDN('L'),LEGDN('R'),a('L'),a('R')])
    if k=='hbb':
        def r(m):
            b=m.back('T9');m.reach('arm','R',np.array([-.045,b[1],b[2]-.030]),(-1,-.35,-.35));m.hand('R',(.42,1,.0),(.0,.05,1))
        def l(m):
            b=m.back('C7');m.reach('arm','L',np.array([.085,b[1]+.02,b[2]-.080]),(.75,1,.1));m.hand('L',(-.45,-1,-.05),(0,0,-1))
        return dict(clavL=(0,0,24),scapL=(0,0,28),clavR=(0,-10,0),scapR=(-10,0,0),limbs=[LEGDN('L'),LEGDN('R'),r,l])
    if k=='child':
        def leg(s):
            g=1 if s=='L' else -1
            return lambda m:(m.limb('leg',s,(g*.22,-CH[1],1),(-g*.10,-.08,-1)),m.foot(s,(-g*.05,-.20,-1),(0,-1,.20)))
        def arm(s):
            g=1 if s=='L' else -1
            def f(m):
                fl=m.pos['knee.'+s][1]-.052;p=m.pos['shoulder.'+s];y=fl+CH[2];dy=p[1]-y;d=math.sqrt(max(1e-4,(as_*.985)**2-dy*dy));m.reach('arm',s,np.array([p[0]+g*.02,y,p[2]+d]),(g*.5,.5,0));m.hand(s,(0,-.02,1),(0,1,0))
            return f
        return dict(root=rv((CH[0],0,0)),lum=(26,0,0),tho=(20,0,0),neck=(CH[3],0,0),clavL=(0,0,26),scapL=(0,0,30),clavR=(0,0,-26),scapR=(0,0,-30),limbs=[leg('L'),leg('R'),arm('L'),arm('R')])
    if k=='cobra':
        def leg(s):
            g=1 if s=='L' else -1
            return lambda m:(m.limb('leg',s,(g*.06,-LEGY[0],-1),(g*.04,-LEGY[1],-1),X),m.foot(s,(0,-.15,-1),(0,-1,.15)))
        def arm(s):
            g=1 if s=='L' else -1
            return lambda m:(m.limb('arm',s,(g*.03,-1,.10),(-g*.10,-.02,1)),m.hand(s,(0,-.12,1),(0,1,.12)))
        return dict(root=rv((88,0,0)),lum=(-COB[0]*.62,0,0),tho=(-COB[0]*.38,0,0),neck=(-22,0,0),limbs=[leg('L'),leg('R'),arm('L'),arm('R')])
    return P0(k,m)
COB=[34];LEGY=[.13,.09];CH=[54,.12,.053,-22]
def back(m,k):# point on the back surface at a vertebra, for either model
    y=m.J[k][1]
    if m.name=='anat':v=np.concatenate([m.P[i] for i,g in m.bones.items() if g==k and i not in ()]);z=v[np.abs(v[:,0])<.012][:,2].min()-.006
    else:v=m.V[np.unique([a for f in F for a,_ in f])];z=v[(np.abs(v[:,1]-y)<.012)&(np.abs(v[:,0])<.03)][:,2].min()
    return ap(m.S[k],np.array([0,y,z]))
import body
body.Model.back=back;pass
Q.P=P4;poses3.Q.P=P4
R0=(0,0,0)
CUR4={k:dict(L=(3,3,2),R=(3,3,2)) for k in('neckrot','levsc','scal','neckext','chin','child','cobra','sidebend')}|{'tri':dict(L=(50,55,25),R=(8,10,5)),'bic':dict(L=(45,45,20),R=(45,45,20)),'hbb':dict(L=(70,80,40),R=(70,80,40))}
CAM4={'neckrot':((.1,.05,1),(0,.50,0),.78,1.05),'levsc':((.25,.1,1),(0,.49,.03),.80,1.05),'scal':((.05,.05,1),(0,.50,0),.80,1.05),'neckext':((-1,.05,.25),(0,.50,0),.80,1.05),'chin':((-1,.03,.12),(0,.50,.02),.78,1.05),
'sidebend':((.05,.06,1),(.05,.12,0),2.15,.70),'tri':((-.25,.08,-1),(0,.42,0),1.05,1.0),'bic':((-.75,.12,-.75),(0,.22,-.05),1.15,.9),'hbb':((-.12,.06,-1),(0,.38,0),1.0,1.0),'child':((-1,.30,.35),(0,.0,.30),.95,1.9),'cobra':((-1,.28,.35),(0,.08,-.12),.95,2.2)}
