from body import *
B=lambda d,x=0:np.array([x,math.sin(math.radians(d)),math.cos(math.radians(d))]) # supine: 0 = along the floor to the feet, 90 = up
ARMDN=lambda s:(lambda m:(m.limb('arm',s,(.12 if s=='L' else -.12,-1,0),(.05 if s=='L' else -.05,-1,.12)),m.hand(s,(0,-1,.1),(1 if s=='L' else -1,0,0))))
LEGDN=lambda s:(lambda m:(m.limb('leg',s,(.03 if s=='L' else -.03,-1,0),(0,-1,0),X),m.foot(s,(.12 if s=='L' else -.12,0,1),Y)))
def SIT(s,x=.12):
    sg=1 if s=='L' else -1
    return lambda m:(m.limb('leg',s,(x*sg,-.03,1),(0,-1,.02)),m.foot(s,(.1*sg,0,1),Y))
SUP=rv((-90,0,0))
LIE={'kneechest':[-100,-6],'fig4':[-96,-6],'ham':[-92,-6]} # head on a pillow
if os.path.exists('/tmp/b/lie.json'):LIE=json.load(open('/tmp/b/lie.json'))
def P(k,m):
    sc=m.L('hip','knee','R')/.4
    if k in('map',):return dict(limbs=[LEGDN('L'),LEGDN('R'),lambda m:(m.limb('arm','L',(.35,-1,0),(.3,-1,.05)),m.hand('L',(.25,-1,0),(0,0,-1))),lambda m:(m.limb('arm','R',(-.35,-1,0),(-.3,-1,.05)),m.hand('R',(-.25,-1,0),(0,0,-1)))])
    if k=='stand':return dict(limbs=[LEGDN('L'),LEGDN('R'),ARMDN('L'),ARMDN('R')])
    if k=='neckside':return dict(neck=(0,0,-36),limbs=[SIT('L'),SIT('R'),ARMDN('L'),ARMDN('R')])
    if k=='neckfwd':return dict(neck=(42,0,0),limbs=[SIT('L'),SIT('R'),ARMDN('L'),ARMDN('R')])
    if k=='twist':
        def a(s):
            g=1 if s=='L' else -1
            def f(m):
                o='R' if s=='L' else 'L';T=m.S['T4'][:3,:3];t=m.pos['shoulder.'+o]+T@np.array([g*.07,-.09,.10+(.03 if s=='L' else 0)]);m.reach('arm',s,t,T@np.array([g*.5,-1,.35]));m.hand(s,T@np.array([-g*.75,.55,-.1]),T@np.array([-g*.05,.1,1]))
            return f
        return dict(tho=(0,-34,0),lum=(0,-6,0),neck=(0,-15,0),clavL=(0,-14,0),clavR=(0,14,0),scapL=(0,-10,0),scapR=(0,10,0),limbs=[SIT('L'),SIT('R'),a('R'),a('L')])
    if k=='pec':
        def f(m):
            T=m.S['T4'][:3,:3];m.limb('arm','R',(-1,.05,-.02),(-.03,1,.12));m.hand('R',(0,1,.05),(0,0,-1))
        return dict(root=rv((0,38,0)),clavR=(0,0,0),limbs=[f,lambda m:m.limb('leg','L',(.1,-1,.25),(0,-1,-.12)),lambda m:m.limb('leg','R',(-.05,-1,-.18),(0,-1,-.1),X),lambda m:(m.foot('L',(.3,0,1),Y),m.foot('R',(.1,0,1),Y)),ARMDN('L')])
    if k=='cross':
        def f(m):
            m.limb('arm','R',(.62,-.02,.78),(.95,.05,.32));m.hand('R',(.95,.02,.3),(.2,.2,1))
        def g(m):
            e=m.pos['elbow.R'];m.reach('arm','L',e+np.array([.085,-.055,.075]),(.7,-1,.2));m.hand('L',(-.75,.62,.0),(.15,.1,1))
        return dict(clavR=(0,14,0),scapR=(0,10,0),limbs=[f,g,LEGDN('L'),LEGDN('R')])
    bent=lambda s:(lambda m:(m.reach('leg',s,m.pos['hip.'+s]+np.array([0,-.035,.50*sc]),(0,1,.2)),m.foot(s,(0,0,1),Y)))
    if k=='kneechest':
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                kn=m.pos['knee.R'];d=n(m.pos['ankle.R']-kn);m.reach('arm',s,kn+d*.10+np.array([g*.075,.062,.015]),(g,.1,.4));m.hand(s,(-g*.9,.15,.45),(0,.75,.65))
            return f
        return dict(root=rv((LIE[k][0],0,0)),neck=(LIE[k][1],0,0),clavL=(0,-16,0),clavR=(0,16,0),lum=(16,0,0),tho=(4,0,0),limbs=[bent('L'),lambda m:(m.limb('leg','R',B(130),B(14)),m.foot('R',B(80),B(170))),h('L'),h('R')])
    if k=='fig4':
        def r(m):
            kn=m.pos['knee.L'];th=n(kn-m.pos['hip.L']);t=kn-th*.075+np.array([.03,.03,-.075]);m.reach('leg','R',t,(-1,.12,-.1));a=n(m.pos['ankle.R']-m.pos['knee.R']);m.foot('R',n(np.array([.25,.9,.35])-a*(np.array([.25,.9,.35])@a)),-a)
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                kn=m.pos['knee.L'];th=n(kn-m.pos['hip.L']);m.reach('arm',s,kn-th*.15+np.array([g*.085,.02,.07]),(g,-.5,.3));m.hand(s,(-g*.75,.3,.55),(g*.6,-.1,.8))
            return f
        return dict(root=rv((LIE[k][0],0,0)),neck=(LIE[k][1],0,0),clavL=(0,-16,0),clavR=(0,16,0),lum=(8,0,0),limbs=[lambda m:(m.limb('leg','L',B(113),B(6)),m.foot('L',B(80),B(170))),r,h('L'),h('R')])
    if k=='lunge':
        def r(m):
            m.limb('leg','R',(-.02,-math.cos(.42),-math.sin(.42)),(0,-.03,-1));m.foot('R',(0,-.28,-1),(0,-.96,.28))
        def l(m):
            fl=m.pos['knee.R'][1]-.052;t=np.array([m.pos['hip.L'][0]+.02,fl+m.J['ankle.L'][1]-m.floor0,m.pos['hip.L'][2]+.47*sc]);m.reach('leg','L',t,(0,.3,1));m.foot('L',(.03,0,1),Y)
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                kn=m.pos['knee.L'];th=n(kn-m.pos['hip.L']);m.reach('arm',s,kn-th*(.12 if s=='L' else .10)+np.array([g*.05-.01,.085,0]),(g,-.2,-1));m.hand(s,(-g*.3,-.12,1),(0,1,.15))
            return f
        return dict(root=rv((-6,0,0)),limbs=[r,l,h('L'),h('R')])
    if k=='ham':
        def h(s):
            g=1 if s=='L' else -1
            def f(m):
                kn=m.pos['knee.R'];d=n(m.pos['ankle.R']-kn);m.reach('arm',s,kn-d*.21+np.array([g*.08,0,.075]),(g,-.4,.2));m.hand(s,(-g*.8,.45,.35),(g*.25,-.2,.95))
            return f
        return dict(root=rv((LIE[k][0],0,0)),neck=(LIE[k][1],0,0),clavL=(0,-16,0),clavR=(0,16,0),lum=(4,0,0),limbs=[bent('L'),lambda m:(m.limb('leg','R',B(97),B(88),X),m.foot('R',B(178),B(268))),h('L'),h('R')])
    if k=='quad':
        def r(m):
            m.limb('leg','R',(0,-1,-.10),(0,.90,-.48));a=n(m.pos['ankle.R']-m.pos['knee.R']);m.foot('R',n(np.array([0,.68,-.35])),n(np.array([0,.35,.75])*-1))
            t=m.pos['ankle.R'];m.reach('arm','R',t+np.array([-.055,.085,-.0]),(-.5,0,-1));m.hand('R',(.25,-1,-.15),(-1,-.2,0))
        def h(m):m.reach('arm','L',m.pos['shoulder.L']+np.array([.02,-.08,.50*sc]),(.5,-1,0));m.hand('L',(0,1,.12),(0,.12,-1))
        return dict(clavR=(0,-12,0),scapR=(-14,0,0),limbs=[LEGDN('L'),r,h])
    if k in('calf','calfbent'):
        st=k=='calf';le=math.radians(27 if st else 20)
        def r(m):
            if st:m.limb('leg','R',(0,-math.cos(le),-math.sin(le)),(0,-math.cos(le),-math.sin(le)),X)
            else:m.limb('leg','R',(0,-1,.06),(0,-math.cos(.56),-math.sin(.56)))
            m.foot('R',(0,0,1),Y)
        def l(m):
            t=m.pos['ankle.R']+np.array([-2*m.pos['hip.R'][0],0,(.62 if st else .36)*sc]);m.reach('leg','L',t,(0,.2,1));m.foot('L',(0,0,1),Y)
        def h(s):
            g=1 if s=='L' else -1
            return lambda m:(m.reach('arm',s,np.array([g*.19,m.pos['shoulder.'+s][1]-.04,m.pos['shoulder.'+s][2]+(.42 if st else .44)*sc]),(g*.5,-1,0)),m.hand(s,(0,1,.1),(0,.1,-1)))
        return dict(root=rv((le*57.3*.55 if st else 8,0,0)),limbs=[r,l,h('L'),h('R')])
    if k=='plantar':
        def r(m):
            kn=m.pos['knee.L'];t=kn+np.array([.03,.095,-.10]);m.reach('leg','R',t,(-1,.18,.5));a=n(m.pos['ankle.R']-m.pos['knee.R']);f=np.array([.15,-.35,1.]);f=n(f-a*(f@a));m.foot('R',n(f-a*.12),-a,38)
        def h(m):
            t=ap(m.S['foot.R'],m.J['toe.R']);m.reach('arm','R',t+np.array([-.03,.125,-.045]),(-1,-.2,0));m.hand('R',(.35,-.75,.5),(-.5,.35,.8))
        def g(m):
            a=m.pos['ankle.R'];m.reach('arm','L',a+np.array([.02,.10,-.075]),(1,-.2,-.2));m.hand('L',(-.7,-.35,.45),(.2,1,.1))
        return dict(root=rv((8,0,0)),tho=(22,0,0),lum=(14,0,0),neck=(18,0,0),limbs=[SIT('L',.05),r,h,g])
def build(k,m):
    m.floor0=0 if m.name=='anat' else m.V[:,1][list({a for f in F for a,_ in f})].min()
    m.miss=0;m.solve(P(k,m));return m

def lie():
    """supine: find the trunk and neck angle at which buttocks, upper back and head all rest on one plane"""
    m=Skin();V=m.V;ax=np.abs(V[:,0])<.12;back=V[:,2]<m.J['root'][2]
    use=np.zeros(len(V),bool);use[list({a for f in F for a,_ in f})]=1
    gp=use&(V[:,1]<.12)&(V[:,1]>-.12)&ax;gt=use&(V[:,1]>.28)&(V[:,1]<.48)&ax;gh=use&(V[:,1]>.62)&ax
    for k in LIE:
        def f(r,e):
            LIE[k][:]=[r,e];build(k,m);v=m.verts()[:,1];return v[gp].min(),v[gt].min(),v[gh].min()
        lo,hi=-125,-70
        for _ in range(22):
            c=(lo+hi)/2;a,b,_h=f(c,0)
            if b<a:lo=c
            else:hi=c
        r=c;c=-6
        print(k,LIE[k],f(r,c))
    json.dump(LIE,open('/tmp/b/lie.json','w'))
if __name__=='__main__':lie()
