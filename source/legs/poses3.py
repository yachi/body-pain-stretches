"""Extra lower-limb stretches for phase 3."""
import poses as Q
from poses import *
P0=Q.P
def HANG(s,out=.12):return ARMDN(s)
def P3(k,m):
    sc=m.L('hip','knee','R')/.4;bent=lambda s:(lambda m:(m.reach('leg',s,m.pos['hip.'+s]+np.array([0,-.035,.50*sc]),(0,1,.2)),m.foot(s,(0,0,1),Y)))
    if k=='addx': # supine, right knee pulled toward the left shoulder
        def r(m):
            m.limb('leg','R',(.50,.84,-.24),(.42,.02,.91));a=n(m.pos['ankle.R']-m.pos['knee.R']);u=np.array([-.2,.9,.4]);u=n(u-a*(u@a));m.foot('R',n(u+a*.3),-a)
        def h(s):
            def f(m):
                kn=m.pos['knee.R'];d=n(m.pos['ankle.R']-kn)
                if s=='L':m.reach('arm','L',kn+np.array([.02,.075,.03]),(1,.1,.3));m.hand('L',(-.8,-.05,.45),(.1,.95,-.1))
                else:m.reach('arm','R',kn+d*.12+np.array([-.085,.03,.0]),(-1,-.1,.4));m.hand('R',(.35,.75,.55),(-.8,.4,.2))
            return f
        return dict(root=rv((LIE['kneechest'][0],0,0)),neck=(LIE['kneechest'][1],0,0),clavL=(0,-16,0),clavR=(0,10,0),lum=(10,0,0),limbs=[lambda m:(m.reach('leg','L',m.pos['hip.L']+np.array([0,-.055,.50*sc]),(0,1,.2)),m.foot('L',(0,0,1),Y)),r,h('L'),h('R')])
    if k=='hipir': # supine, feet wide, right knee drops inward
        def r(m):m.reach('leg','R',m.pos['hip.R']+np.array([-.17*sc,-.035,.44*sc]),(.62,1,.1));m.foot('R',(-.05,0,1),Y)
        def l(m):m.reach('leg','L',m.pos['hip.L']+np.array([.13*sc,-.035,.48*sc]),(0,1,.2));m.foot('L',(.05,0,1),Y)
        def a(s):
            g=1 if s=='L' else -1;return lambda m:(m.limb('arm',s,(g*.35,-.07,1),(g*.10,-.03,1)),m.hand(s,(0,-.02,1),(0,1,0)))
        return dict(root=rv((LIE['ham'][0],0,0)),neck=(LIE['ham'][1],0,0),limbs=[r,l,a('L'),a('R')])
    if k=='butterfly':
        def r(s):
            g=1 if s=='L' else -1
            return lambda m:(m.reach('leg',s,np.array([g*.035,m.pos['hip.'+s][1]-.055,m.pos['hip.'+s][2]+.30*sc]),(g*1.,.32,.35)),m.foot(s,(g*-.12,-.05,1),(g*1,.25,.0)))
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                a=m.pos['ankle.'+s];m.reach('arm',s,a+np.array([g*.055,.085,-.055]),(g,-.1,-.3));m.hand(s,(-g*.35,-.55,.75),(g*.55,.7,.45))
            return f
        return dict(root=rv((8,0,0)),lum=(8,0,0),tho=(14,0,0),neck=(6,0,0),limbs=[r('L'),r('R'),h('L'),h('R')])
    if k=='sidelunge':
        def r(m):m.limb('leg','R',(-.66,-.75,.02),(-.66,-.75,.02),X);m.foot('R',(-.12,0,1),Y)
        def l(m):
            t=np.array([m.pos['hip.L'][0]+.17*sc,m.pos['ankle.R'][1],m.pos['hip.L'][2]+.10*sc]);m.reach('leg','L',t,(.45,.1,1));m.foot('L',(.25,0,1),Y)
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                if s=='R':
                    kn=m.pos['knee.R'];th=n(kn-m.pos['hip.R']);m.reach('arm','R',kn-th*.17+np.array([.01,.02,.085]),(-1,-.1,-.5));m.hand('R',n(th*.8+np.array([.35,0,-.1])),(0,.35,1));return
                kn=m.pos['knee.L'];th=n(kn-m.pos['hip.L']);m.reach('arm',s,kn-th*(.10 if s=='L' else .16)+np.array([g*.04,.085,.02]),(g,-.2,-.6));m.hand(s,(-g*.45,-.25,.85),(0,1,.3))
            return f
        return dict(root=rv((28,0,0)),neck=(-14,0,0),limbs=[r,l,h('L'),h('R')])
    if k=='itb': # right leg crossed behind the left, trunk leaning left
        def l(m):m.limb('leg','L',(.03,-1,.72),(.03,-1,-.62),X);m.foot('L',(.05,0,1),Y)
        def r(m):
            t=np.array([m.pos['ankle.L'][0]+.095,m.pos['ankle.L'][1],m.pos['ankle.L'][2]-.29*sc]);m.reach('leg','R',t,(0,.1,1));m.foot('R',(-.05,0,1),Y)
        def h(m):m.reach('arm','L',m.pos['shoulder.L']+np.array([.40*sc,-.10,.06]),(.2,-1,-.2));m.hand('L',(.1,1,.05),(-1,.1,0))
        def g(m):m.reach('arm','R',m.pos['hip.R']+np.array([-.075,.10,.03]),(-1,.1,-.5));m.hand('R',(.5,-.6,.35),(-.8,-.1,.2))
        return dict(root=rv((-2,0,-9)),lum=(0,0,-6),tho=(0,0,-6),neck=(0,0,10),limbs=[l,r,h,g])
    if k=='calftoe':
        o=P0('calfbent',m);L_=list(o['limbs']);L_.insert(1,lambda m:m.foot('R',(0,0,1),Y,42));o['limbs']=L_;return o
    if k=='shin': # standing, top of the right foot on a chair behind
        th=math.radians(50);s_=n(np.array([0,-.22,-1.]));f0=np.array([0,-s_[2]*-1,0]);f0=np.array([0,s_[2],-s_[1]]);f=math.cos(th)*f0+math.sin(th)*s_;u=math.cos(th)*-s_+math.sin(th)*f0
        def r(m):m.limb('leg','R',(-.02,-1,-.04),s_);m.foot('R',f,u,-30)
        def h(m):m.reach('arm','L',m.pos['shoulder.L']+np.array([.02,-.08,.50*sc]),(.5,-1,0));m.hand('L',(0,1,.12),(0,.12,-1))
        return dict(limbs=[LEGDN('L'),r,h,ARMDN('R')])
    if k=='invert':
        o=P0('plantar',m);r0=o['limbs'][1]
        def r(m):
            r0(m);a=n(m.pos['ankle.R']-m.pos['knee.R']);F0=m.S['foot.R'][:3,:3]@n(m.J['toe.R']-m.J['heel.R']);u=-a;best=None
            for sg in(1,-1):
                R=rot(F0,38*sg);uu=R@u
                if best is None or uu[1]<best[1]:best=uu
            ff=n(F0+a*.40);m.foot('R',ff,best)
        def h(m):
            t=ap(m.S['foot.R'],m.J['toe.R']);R_=m.S['foot.R'][:3,:3];d=R_@Y;m.reach('arm','R',t+d*.055+np.array([-.075,.03,-.02]),(-1,-.2,0));m.hand('R',n(np.array([.85,-.25,.2])),n(d+np.array([0,.3,.2])))
        o['limbs'][1]=r;o['limbs'][2]=h;return o
    return P0(k,m)
Q.P=P3
CUR3={'addx':dict(L=(40,45,20),R=(40,45,20)),'hipir':dict(L=(5,5,3),R=(5,5,3)),'butterfly':dict(L=(40,45,25),R=(40,45,25)),'sidelunge':dict(L=(20,15,8),R=(20,15,8)),'itb':dict(L=(0,0,0),R=(20,20,10)),'calftoe':dict(L=(0,0,0),R=(0,0,0)),'shin':dict(L=(3,3,2)),'invert':dict(R=(35,40,25),L=(35,30,15))}
CAM3={'addx':((-.75,.75,.55),(.05,.12,-.08),1.05,1.6),'hipir':((-.35,.45,1),(0,.12,.0),1.05,1.25),'butterfly':((.25,.35,1),(0,.22,.12),1.15,1.05),'sidelunge':((.1,.1,1),(-.08,.0,0),1.75,.95),'itb':((.12,.06,1),(.05,-.02,0),1.95,.72),'calftoe':((-1,.08,.12),(0,-.05,.12),1.85,.8),'shin':((-1,.1,.18),(0,-.05,-.1),1.85,.8),'invert':((-.45,.35,1),(-.02,.12,.28),1.0,1.1)}
