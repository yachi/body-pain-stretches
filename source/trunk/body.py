"""Whole-body posing. One pose spec drives two models: Skin (MakeHuman) and Anat (BodyParts3D).
Axes: x = subject's left, y = up, z = forward. Units: metres."""
import sys;sys.path[:0]=['/tmp/sc','/tmp/b']
import re,json,os,math,numpy as np
import arm as AM
from arm import V0,VT,F,G,W,RIG,head,rot,n
from bp import part,A
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Ro
X,Y,Z=np.eye(3)
rv=lambda v:Ro.from_rotvec(np.radians(v)).as_matrix()
def about(R,c,to=None):
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=(c if to is None else to)-R@c;return M
def ap(M,p):return M[:3,:3]@p+M[:3,3]
def slerp(a,b,t):return a@Ro.from_rotvec(Ro.from_matrix(a.T@b).as_rotvec()*t).as_matrix()
def frame(d,a):
    d=n(np.array(d,float));a=np.array(a,float);a=n(a-d*(a@d));return np.stack([d,a,np.cross(d,a)],1)
def ik(a,t,l1,l2,pole):
    v=t-a;D=np.linalg.norm(v);D2=min(D,(l1+l2)*.998);u=v/D;c=(l1*l1+D2*D2-l2*l2)/(2*l1*D2);c=np.clip(c,-1,1);s=math.sqrt(1-c*c)
    p=np.array(pole,float);p=n(p-u*(p@u));k=a+l1*(u*c+p*s);e=a+u*D2;return n(k-a),n(e-k),D-D2
class Model:
    def solve(m,pose):
        """fills m.S: segment -> 4x4 global"""
        J=m.J;S={};R=pose.get('root',np.eye(3));S['pelvis']=about(R,J['root'],np.zeros(3))
        cur=S['pelvis'];piv=m.PIV;groups=dict(lum=[k for k in piv if k[0]=='L'],tho=[k for k in piv if k[0]=='T'],cer=[k for k in piv if k[0] in 'CH'])
        for g,key in(('lum','lum'),('tho','tho'),('cer','neck')):
            r=np.array(pose.get(key,(0,0,0)),float)/len(groups[g])
            ch=pose.get('chin',0) if g=='cer' else 0
            for k in groups[g]:cur=cur@about(rv(r+np.array([(ch if k in('H','C1') else -ch*.38 if k in('C7','C6','C5','C4') else 0),0,0])),J[k]);S[k]=cur
        m.S=S;m.pos={};th=S[m.CLAV]
        for s in 'LR':
            c=pose.get('clav'+s,(0,0,0));S['clav.'+s]=th@about(rv(c),J['sc.'+s]);S['scap.'+s]=S['clav.'+s]@about(rv(pose.get('scap'+s,(0,0,0))),J['ac.'+s])
            m.pos['shoulder.'+s]=ap(S['clav.'+s],J['shoulder.'+s]);m.pos['hip.'+s]=ap(S['pelvis'],J['hip.'+s])
        for fn in pose['limbs']:fn(m)
        return S
    L=lambda m,a,b,s:np.linalg.norm(m.J[a+'.'+s]-m.J[b+'.'+s])
    def limb(m,k,s,d1,d2,axis=None):
        """k='arm'|'leg'; directions in world; axis = hinge axis when the joint is straight"""
        a,b,c=('shoulder','elbow','wrist') if k=='arm' else('hip','knee','ankle');J=m.J;d1=n(np.array(d1,float));d2=n(np.array(d2,float))
        x=np.cross(d1,d2);axis=axis if axis is not None else (-X if k=='arm' else X)
        if np.linalg.norm(x)<.13:x=np.array(axis,float)
        r1=n(J[b+'.'+s]-J[a+'.'+s]);r2=n(J[c+'.'+s]-J[b+'.'+s]);h=m.HINGE[k+s]
        R1=frame(d1,x)@frame(r1,h).T;R2=frame(d2,x)@frame(r2,h).T
        p=m.pos[a+'.'+s];S=m.S;u,l=('uarm','larm') if k=='arm' else('thigh','shank')
        S[f'{u}.{s}']=about(R1,J[a+'.'+s],p);q=ap(S[f'{u}.{s}'],J[b+'.'+s]);S[f'{l}.{s}']=about(R2,J[b+'.'+s],q);e=ap(S[f'{l}.{s}'],J[c+'.'+s]);m.pos[b+'.'+s]=q;m.pos[c+'.'+s]=e
        S[('hand.' if k=='arm' else 'foot.')+s]=about(R2,J[c+'.'+s],e)
        if k=='leg':S['toes.'+s]=S['foot.'+s];S['patella.'+s]=about(slerp(R1,R2,.5),J['knee.'+s],q)
        else:S['radius.'+s]=S['larm.'+s];S['larm2.'+s]=S['larm.'+s]
    def reach(m,k,s,t,pole):
        a,b,c=('shoulder','elbow','wrist') if k=='arm' else('hip','knee','ankle')
        d1,d2,miss=ik(m.pos[a+'.'+s],np.array(t,float),m.L(a,b,s),m.L(b,c,s),pole);m.limb(k,s,d1,d2,np.cross(d1,np.array(pole,float))*(-1));m.miss=max(getattr(m,'miss',0),miss)
    def hand(m,s,f,dors):
        J=m.J;R=frame(f,dors)@m.HAND[s].T;e=m.pos['wrist.'+s];m.S['hand.'+s]=about(R,J['wrist.'+s],e)
        # forearm twist follows the hand
        L=m.S['larm.'+s];q=m.pos['elbow.'+s];ax=n(e-q);rel=R@L[:3,:3].T;r=Ro.from_matrix(rel).as_quat();tw=2*math.degrees(math.atan2(r[:3]@ax,r[3]));tw=(tw+180)%360-180
        m.tw=tw;T=lambda k:about(rot(ax,tw*k),q)@L;m.S['radius.'+s]=T(1.);m.S['larm2.'+s]=T(.6)
    def foot(m,s,f,up,toe=0):
        J=m.J;R=frame(f,up)@frame(n(J['toe.'+s]-J['heel.'+s]),Y).T;e=m.pos['ankle.'+s];m.S['foot.'+s]=about(R,J['ankle.'+s],e)
        ax=R@X;m.S['toes.'+s]=about(rot(ax,-toe),ap(m.S['foot.'+s],J['toe.'+s]))@m.S['foot.'+s]
# ------------------------------------------------ skin
class Skin(Model):
    name='skin'
    def __init__(m):
        m.V=V0*.1;h=lambda b,e='head':head(b,e)*.1;J={'root':h('pelvis.R')*np.array([0,1,1.])}
        for k,b in(('L4','spine04'),('L2','spine03'),('T9','spine02'),('T4','spine01'),('C7','neck01'),('C5','neck02'),('C3','neck03'),('H','head')):J[k]=h(b)
        m.PIV=['L4','L2','T9','T4','C7','C5','C3','H'];m.CLAV='T4'
        for s in 'LR':
            J['sc.'+s]=h('clavicle.'+s);J['ac.'+s]=h('shoulder01.'+s);J['shoulder.'+s]=h('upperarm01.'+s);J['elbow.'+s]=h('lowerarm01.'+s);J['wrist.'+s]=h('wrist.'+s)
            J['hip.'+s]=h('upperleg01.'+s);J['knee.'+s]=h('lowerleg01.'+s);J['ankle.'+s]=h('foot.'+s);J['toe.'+s]=np.mean([h(f'toe{i}-1.'+s) for i in range(1,6)],0);J['heel.'+s]=J['ankle.'+s]*np.array([1,0,1])+Y*J['toe.'+s][1]
        m.J=J;m.HINGE={};m.HAND={}
        for s in 'LR':
            u=n(J['elbow.'+s]-J['shoulder.'+s]);l=n(J['wrist.'+s]-J['elbow.'+s]);m.HINGE['arm'+s]=n(np.cross(u,l));m.HINGE['leg'+s]=X
            f=n(h('finger3-1.'+s)-J['wrist.'+s]);lat=h('finger2-1.'+s)-h('finger5-1.'+s);d=n(np.cross(f,lat));tip=h('finger3-3.'+s,'tail')-h('finger3-1.'+s);d=-d if tip@d>0 else d;m.HAND[s]=frame(f,d)
        mp={'root':'pelvis','spine05':'pelvis','spine04':'L4','spine03':'L2','spine02':'T9','spine01':'T4','neck01':'C7','neck02':'C5','neck03':'C3'}
        B=list(W);sg=[]
        for b in B:
            s=b[-1] if b[-2:] in('.L','.R') else '';k=b[:-2] if s else b
            if b in mp:g=mp[b]
            elif k in('pelvis',):g='pelvis'
            elif k=='clavicle':g='clav.'+s
            elif k=='shoulder01':g='sh.'+s
            elif k.startswith('upperarm'):g='uarm.'+s
            elif k=='lowerarm01':g='larm.'+s
            elif k=='lowerarm02':g='larm2.'+s
            elif k.startswith(('wrist','finger','metacarp')):g='hand.'+s if not re.match('finger[2-5]-',k) else 'f'+k[6:]+'.'+s
            elif k.startswith('upperleg'):g='thigh.'+s
            elif k.startswith('lowerleg'):g='shank.'+s
            elif k=='foot':g='foot.'+s
            elif k.startswith('toe'):g='toes.'+s
            elif k=='breast':g='T9'
            else:g='H'
            sg.append(g)
        m.segs=sorted(set(sg));ix={g:i for i,g in enumerate(m.segs)};w=np.zeros((len(V0),len(m.segs)))
        for b,g in zip(B,sg):
            for i,x in W[b]:w[int(i),ix[g]]+=x
        m.w=w/np.maximum(w.sum(1,keepdims=True),1e-9)
        # shorts: the body's own surface between two planes, cut exactly at the hems
        hy,ky=J['hip.R'][1],J['knee.R'][1];m.top=hy+.085;m.bot=hy-.56*(hy-ky)
        P=[];ix={};out=[]
        def pt(a,b,t):
            k=(a,b,round(t,6));return ix.setdefault(k,len(P)) if k in ix else (P.append((a,b,t)),ix.setdefault(k,len(P)-1))[1]
        def clip(poly,h,sg):
            r=[]
            for i,p in enumerate(poly):
                q=poly[(i+1)%len(poly)];yp,yq=sg*(m.V[p[0],1]*(1-p[2])+m.V[p[1],1]*p[2]-h),sg*(m.V[q[0],1]*(1-q[2])+m.V[q[1],1]*q[2]-h)
                if yp>=0:r.append(p)
                if (yp>=0)!=(yq>=0) and p[2]==q[2]==0:
                    i0,i1,t=p[0],q[0],yp/(yp-yq);r.append((i0,i1,t) if i0<i1 else (i1,i0,1-t))
            return r
        m.hide=set()
        for fi,f in enumerate(F):
            v=[a for a,_ in f];y=m.V[v,1]
            if np.abs(m.V[v,0]).max()>.3 or y.max()<m.bot or y.min()>m.top:continue
            if y.min()>m.bot+.035 and y.max()<m.top-.03:m.hide.add(fi)
            p=clip([(a,a,0.) for a in v],m.top,-1);p=clip(p,m.bot,1) if len(p)>2 else p
            if len(p)>2:out.append([pt(*q) for q in p])
        m.shorts=out;m.sp=P
    def shortv(m,V):
        a,b,t=map(np.array,zip(*m.sp));t=t[:,None];return V[a]*(1-t)+V[b]*t
    def verts(m,curl=None):
        S=dict(m.S)
        for s in 'LR':
            S['sh.'+s]=about(slerp(S['clav.'+s][:3,:3],S['uarm.'+s][:3,:3],.4),m.J['shoulder.'+s],m.pos['shoulder.'+s])
            c=(curl or {}).get(s,(8,10,5));dr=m.HAND[s][:,1]
            for f in '2345':
                M=S['hand.'+s]
                for j,a in zip('123',c):
                    b=f'finger{f}-{j}.'+s;p=head(b)*.1;t=n(head(b,'tail')*.1-p);ax=n(np.cross(dr,t));ax=ax if (rot(ax,1)@t)@dr<0 else -ax
                    M=M@about(rot(ax,a),p);S[f'f{f}-{j}.'+s]=M
        A_=np.stack([S[g] for g in m.segs]);return np.einsum('nk,kij,nj->ni',m.w,A_,np.c_[m.V,np.ones(len(m.V))])[:,:3]
# ------------------------------------------------ anatomy
PN={p['id']:p for p in A['parts']}
BAD=re.compile('cuneiform cartilage|corniculate|alar cart|intermediate tendon|elasticus|oblique arytenoid|arytenoid|crico|vocal|eye|papillary|rectus$|superior oblique|inferior oblique|palpebr|anal|perineal|glossus|palatini|uvular|coccygeus|pubococ|iliococ|puborect|raphe|hyo|thyro|laryn|pharyn|orbic|zygomaticus|labii|risor|bucc|mental|nasalis|procerus|corrug|auric|occipitofront|masseter|temporalis|pterygoid|platysma|digastric|epiglot|diaphragm|tooth|incisor|molar|canine|gingiva|check|trochlea|superior tarsal|inferior tarsal|tendinous arch|stapedius|tensor tymp|ossicle|malleus|incus|stapes|cartilage of|conch|levator ani|genio|mylo|bulbo|ischiocav|sphincter|transversus peri|innermost|omohyoid|linea alba',re.I)
class Anat(Model):
    name='anat'
    def __init__(m):
        base=min(PN['FJ3360']['bounds'][0][1],0)
        nm=lambda i:PN[i]['name'];bones={};mus=[]
        LV=dict(zip('First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.split(),range(1,13)))
        for i,p in PN.items():
            N=p['name'];l=N.lower();s='R' if 'right' in l else 'L' if 'left' in l else ''
            if BAD.search(N) and 'rib' not in l:continue
            g=None
            if p['system']=='skeletal' or 'tendon' in l and 0:
                if re.search('^\\w+ (cervical|thoracic|lumbar) vertebra$',l):
                    q=LV[N.split()[0]];g={'c':'C','t':'T','l':'L'}[re.search('(cervical|thoracic|lumbar)',l)[0][0]]+str(q)
                elif N=='Atlas':g='C1'
                elif N=='Axis':g='C2'
                elif 'intervertebral' in l:
                    r=re.search('of (\\w+) (cervical|thoracic|lumbar)',l);g=(r[2][0].upper()+str(LV[r[1].title()])) if r else 'C2' if 'axis' in l else 'T12'
                elif ' rib' in l or 'costal cart' in l:
                    r=re.search('(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth)',l);g='T%d'%LV[r[1].title()] if r else None
                    if 'costal cart' in l:g='T%d'%min(int(g[1:]),7) if g else None
                elif re.search('sternum|manubrium|xiphoid',l):g='T5'
                elif 'sacrum' in l or 'hip bone' in l or 'coccy' in l:g='pelvis'
                elif 'clavicle' in l:g='clav.'+s
                elif 'scapula' in l and 'levator' not in l and 'sub' not in l:g='scap.'+s
                elif 'humerus' in l:g='uarm.'+s
                elif 'ulna' in l:g='larm.'+s
                elif 'radius' in l:g='radius.'+s
                elif re.search('metacarp|carpal|capitate|hamate|lunate|pisif|scaphoid|trapez|triquet|sesamoid bone of .*hand',l) or re.search('phalanx.*(finger|thumb)',l):g='hand.'+s
                elif 'femur' in l:g='thigh.'+s
                elif 'patella' in l:g='patella.'+s
                elif re.search('\\b(tibia|fibula)$',l):g='shank.'+s
                elif re.search('phalanx.*toe',l):g='toes.'+s
                elif re.search('metatars|calcaneus|talus|cuboid|cuneiform|navicular|sesamoid bone of .*foot',l):g='foot.'+s
                elif re.search('occip|pariet|frontal|temporal bone|sphenoid|ethmoid|maxilla|mandible|zygomatic bone|nasal bone|palatine bone|vomer|lacrimal',l):g='H'
                if g:bones[i]=g;continue
            if p['system'] in('muscular','connective') or re.search('fibularis|iliotibial|tibialis|subscapularis|levator scap',l):
                if i in('FJ1476','FJ1476M','FJ1392','FJ1392M') or p['bounds'][1][1]>1.5 and re.search('longus colli|longus cap|rectus cap|obliquus cap',l) and False:continue
                if p['bounds'][0][1]>1.55:continue
                mus.append(i)
        m.bones=bones;m.mus=mus;m.P={i:part(PN[i])[0] for i in list(bones)+mus};m.F={i:part(PN[i])[1] for i in list(bones)+mus}
        B={};[B.setdefault(g,[]).append(i) for i,g in bones.items()]
        g=lambda i:m.P[i];J={};c=lambda k:np.concatenate([g(i) for i in B[k]]).mean(0)
        for i,k in bones.items():
            if re.match('^[TLC]\\d+$',k) and 'vertebra' in PN[i]['name'].lower() and 'disk' not in PN[i]['name'].lower() or PN[i]['name'] in('Atlas','Axis'):
                v=g(i);J[k]=np.array([0,v[:,1].min(),np.quantile(v[:,2],.7)])
        J['H']=np.array([0,g([i for i in bones if PN[i]['name']=='Occipital bone'][0])[:,1].min(),J['C1'][2]])
        m.PIV=[f'L{i}' for i in range(5,0,-1)]+[f'T{i}' for i in range(12,0,-1)]+[f'C{i}' for i in range(7,0,-1)]+['H'];m.CLAV='T4'
        one=lambda t,s:g([i for i in bones if PN[i]['name'].lower()==f"{'right' if s=='R' else 'left'} {t}"][0])
        for s in 'LR':
            fe=one('femur',s);t=fe[fe[:,1]>np.quantile(fe[:,1],0)+.88*np.ptp(fe[:,1])];hd=t[np.abs(t[:,0])<np.abs(t[:,0]).min()+.045];J['hip.'+s]=(hd.min(0)+hd.max(0))/2
            ti=one('tibia',s);J['knee.'+s]=(fe[fe[:,1]<fe[:,1].min()+.02].mean(0)+ti[ti[:,1]>ti[:,1].max()-.02].mean(0))/2;J['knee.'+s][1]+=.012
            ta=one('talus',s);J['ankle.'+s]=(ta.min(0)+ta.max(0))/2;mt=[g(i) for i in B['foot.'+s] if 'metatars' in PN[i]['name'].lower()];J['toe.'+s]=np.mean([v[v[:,2]>v[:,2].max()-.012].mean(0) for v in mt],0);J['heel.'+s]=J['ankle.'+s]*np.array([1,0,1])+Y*J['toe.'+s][1]
            hu=one('humerus',s);t=hu[hu[:,1]>hu[:,1].max()-.045];t=t[np.abs(t[:,0])<np.abs(t[:,0]).min()+.035];J['shoulder.'+s]=t.mean(0)
            ul=one('ulna',s);ra=one('radius',s);J['elbow.'+s]=(hu[hu[:,1]<hu[:,1].min()+.02].mean(0)+ra[ra[:,1]>ra[:,1].max()-.01].mean(0))/2
            J['wrist.'+s]=np.concatenate([one('lunate',s),one('scaphoid',s)]).mean(0);cl=one('clavicle',s);J['sc.'+s]=cl[np.abs(cl[:,0])<np.abs(cl[:,0]).min()+.015].mean(0);J['ac.'+s]=cl[np.abs(cl[:,0])>np.abs(cl[:,0]).max()-.015].mean(0)
        J['root']=(J['hip.L']+J['hip.R'])/2;m.J=J;m.HINGE={};m.HAND={}
        for s in 'LR':
            m.HINGE['leg'+s]=X
            hu=one('humerus',s);d=hu[hu[:,1]<hu[:,1].min()+.03];a=np.linalg.svd(d-d.mean(0),full_matrices=False)[2][0];a=a if a@X<0 else -a;m.HINGE['arm'+s]=a
            H=[g(i) for i in B['hand.'+s]];mc3=[g(i) for i in B['hand.'+s] if 'third metacarpal' in PN[i]['name'].lower()][0];f=n(mc3[mc3[:,1]<np.quantile(mc3[:,1],.1)].mean(0)-J['wrist.'+s])
            mc2=[g(i) for i in B['hand.'+s] if 'second metacarpal' in PN[i]['name'].lower()][0];mc5=[g(i) for i in B['hand.'+s] if 'fifth metacarpal' in PN[i]['name'].lower()][0];lat=mc2.mean(0)-mc5.mean(0);d=np.cross(f,lat)*(1 if s=='R' else -1);pi=one('pisiform',s).mean(0)-J['wrist.'+s];d=-d if pi@d>0 else d;m.HAND[s]=frame(f,d)
        m.seg=sorted(set(bones.values()));cf=os.environ.get('WCACHE','/tmp/b/w.npz')
        if os.path.exists(cf):
            z=np.load(cf);m.w={i:z[i] for i in mus if i in z}
        else:m.w={}
        if len(m.w)<len(mus):
            T={k:cKDTree(np.concatenate([g(i) for i in B[k]])) for k in m.seg}
            for i in mus:
                if i in m.w:continue
                l=PN[i]['name'].lower();s='R' if g(i)[:,0].mean()<0 else 'L';o='L' if s=='R' else 'R';v=g(i);arm='hand' in l or v[:,1].mean()<1.13 and np.abs(v[:,0]).mean()>.2
                D=np.stack([np.full(len(v),9.) if (k.endswith('.'+o) or arm and k.split('.')[0] in('thigh','pelvis','shank') or not arm and np.abs(v[:,0]).max()<.17 and k.split('.')[0] in('hand','radius','larm')) else T[k].query(v,workers=4)[0] for k in m.seg],1)
                q=np.exp(-((D-D.min(1,keepdims=True))/.022)**2);q[q<.01]=0;m.w[i]=(q/q.sum(1,keepdims=True)).astype('f4')
            np.savez(cf,**m.w)
    def verts(m,i):
        v=np.c_[m.P[i],np.ones(len(m.P[i]))]
        if i in m.bones:return (v@m.S[m.bones[i]].T)[:,:3]
        return np.einsum('nk,kij,nj->ni',m.w[i],np.stack([m.S[k] for k in m.seg]),v)[:,:3]
    def length(m,i,k=14):
        """belly path length: slice along the muscle's rest long axis"""
        r=m.P[i];u=np.linalg.svd(r-r.mean(0),full_matrices=False)[2][0];t=(r-r.mean(0))@u;b=np.linspace(t.min(),t.max(),k+1);v=m.verts(i);c=np.array([v[(t>=b[q])&(t<=b[q+1])].mean(0) for q in range(k) if ((t>=b[q])&(t<=b[q+1])).sum()>2]);return np.linalg.norm(np.diff(c,axis=0),axis=1).sum()
if os.environ.get('FULL'):
    import zfull;zfull.install(sys.modules[__name__])
