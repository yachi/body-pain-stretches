import os,sys;sys.path[:0]=['/tmp/b','/tmp/sc']
from poses import *
import poses3 as _p3
import poses4 as _p4
import poses5 as _p5
import poses6 as _p6
import bpy
from mathutils import Vector
CV=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
bw=lambda v:np.asarray(v)@CV.T
def mat(c,r=.5,sss=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Subsurface Weight'].default_value=sss;p.inputs['Subsurface Radius'].default_value=(.01,.004,.002);return m
def add(nm,v,f,mt,sub=0,uv=None):
    me=bpy.data.meshes.new(nm);me.from_pydata(bw(v).tolist(),[],[list(map(int,x)) for x in f]);me.materials.append(mt)
    if uv:
        l=me.uv_layers.new(name='UVMap')
        for i,t in enumerate(uv):l.data[i].uv=t
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new(nm,me);bpy.context.collection.objects.link(o)
    if sub:s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub
    return o
def box(lo,hi,c,al=1):
    x0,y0,z0=lo;x1,y1,z1=hi;v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=add('box',v,f,mat(c,.9))
    o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al
    for p in o.data.polygons:p.use_smooth=False
    return o
def skinmat():
    m=bpy.data.materials.new('skin');m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/tmp/tex/skin.jpg');at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='tint';mx=nt.nodes.new('ShaderNodeVectorMath');mx.operation='MULTIPLY';nt.links.new(im.outputs['Color'],mx.inputs[0]);nt.links.new(at.outputs['Color'],mx.inputs[1]);nt.links.new(mx.outputs[0],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.5;p.inputs['Subsurface Weight'].default_value=.15;p.inputs['Subsurface Radius'].default_value=(.012,.004,.002);return m
def tint(o,rest,m):
    """even out the texture: legs are redder than the trunk in the source image"""
    from PIL import Image
    im=np.asarray(Image.open('/tmp/tex/skin.jpg').convert('RGB'))/255.;im=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4);h,w=im.shape[:2]
    y={}
    for f in F:
        for a,t in f:y[a]=t
    def mean(q):
        c=[im[min(h-1,int((1-VT[y[a]][1])*h)),min(w-1,int(VT[y[a]][0]*w))] for a in y if q(m.V[a])];return np.median(c,0)
    tr=mean(lambda v:abs(v[0])<.13 and .1<v[1]<.45);lg=mean(lambda v:v[1]<-.2 and v[1]>-.7);g=tr/lg;t=np.clip((.02-rest[:,1])/.12,0,1)*np.clip((rest[:,1]+.80)/.10,.35,1)
    c=np.ones((len(rest),4));c[:,:3]=1+(g-1)*t[:,None];A_=o.data.color_attributes.new('tint','FLOAT_COLOR','POINT');A_.data.foreach_set('color',c.ravel())
def compact(v,f):
    u=sorted({a for x in f for a in x});r={a:i for i,a in enumerate(u)};return v[u],[[r[a] for a in x] for x in f]
CUR={'kneechest':dict(L=(45,40,20),R=(45,40,20)),'fig4':dict(L=(40,45,20),R=(40,45,20)),'ham':dict(L=(40,45,20),R=(40,45,20)),'quad':dict(R=(50,60,30),L=(3,3,2)),'plantar':dict(R=(35,40,25),L=(35,30,15)),'cross':dict(L=(35,45,25)),'twist':dict(L=(15,15,8),R=(15,15,8)),'lunge':dict(L=(25,20,10),R=(25,20,10)),'calf':dict(L=(0,0,0),R=(0,0,0)),'calfbent':dict(L=(0,0,0),R=(0,0,0)),'pec':dict(R=(2,2,2))}
CAM={ # direction, target offset from pelvis (m), height of view, aspect
'map':((0,0,1),(0,-.03,0),1.85,.62),'mapb':((0,0,-1),(0,-.03,0),1.85,.62),
'neckside':((.1,.05,1),(0,.50,0),.78,1.05),'neckfwd':((-1,.05,.25),(0,.48,.05),.78,1.05),'twist':((-.35,.12,1),(0,.27,.1),1.12,1.0),'pec':((.35,.1,1),(0,.33,0),1.12,1.05),'cross':((.0,.1,1),(0,.38,.1),.95,1.1),
'kneechest':((-1,.28,.25),(0,.12,-.08),1.0,1.75),'fig4':((.85,.5,.35),(-.02,.14,-.10),1.1,1.5),'ham':((-1,.22,.2),(0,.28,-.05),1.25,1.35),'lunge':((-1,.12,.25),(0,.06,.0),1.62,.95),'quad':((-1,.08,.15),(0,-.05,.1),1.85,.72),
'calf':((-1,.08,.12),(0,-.05,.06),1.85,.8),'calfbent':((-1,.08,.12),(0,-.05,.12),1.85,.8),'plantar':((-.45,.35,1),(-.02,.12,.28),1.0,1.1)}
CAMA={ # anatomy uses its own view when the muscle sits behind
'twist':((-.15,.1,-1),(0,.27,0),1.0,1.0),'cross':((-.75,.12,-.8),(0,.38,0),.85,1.1),'fig4':((-.25,-1,.35),(-.03,.05,-.02),.72,1.1),'lunge':((-.55,.12,1),(0,.0,0),1.3,.85),'plantar':((.9,-.25,.55),(.08,.10,.42),.5,1.1),'quad':((-.8,.05,.7),(0,-.22,0),1.35,.7),'pec':((.1,.05,1),(-.08,.36,0),.9,1.05)}
HIDE={'twist':'trapezius|scapula$x','cross':'trapezius','fig4':'right gluteus maximus|right biceps|long head of right biceps','neckside':'platysma','lunge':'external oblique|internal oblique|transversus abd|right sartorius|rectus abd'}
FD={};CUR.update(_p3.CUR3);CAM.update(_p3.CAM3);CUR.update(_p4.CUR4);CAM.update(_p4.CAM4);CUR.update(_p5.CUR5);CAM.update(_p5.CAM5);CUR.update(_p6.CUR6);CAM.update(_p6.CAM6)
def hlset(k,m):
    N={i:PN[i]['name'].lower() for i in m.mus};pat={
 'neckside':'descending part of right trap|right levator scap|right scalenus|right sternocleido','neckfwd':'descending part of .*trap|splenius|semispinalis c|levator scap','twist':'rhomboid','pec':'right pectoralis','cross':'spinal part of right deltoid|right infraspinatus|right teres minor|right rhomboid',
 'kneechest':'right gluteus maximus|iliocostalis lumb|longissimus thoracis','fig4':'right piriformis|right gluteus (medius|minimus)|right gemellus|right obturator internus','ham':'right (semiten|semimem)|right biceps femoris|short head of right biceps f','lunge':'right psoas|right iliacus|right rectus femoris','quad':'right rectus femoris|right vastus','calf':'right gastrocn|right soleus|right calcaneal','calfbent':'right soleus|right calcaneal','plantar':'right flexor digitorum brevis|right abductor hallucis|of right flexor hallucis brevis|right flexor accessorius|long plantar|lumbrical of right foot'}.get(k)
    return {i for i,l in N.items() if pat and re.search(pat,l)}
from legmus import LM,ids
STR3=dict(lunge='iliacus psoasmaj sart',kneechest='gmax qf',fig4='gmed gmin',addx='piri sgem gmax',hipir='igem obi piri',itb='tfl gmed',quad='rf vl vi vm',butterfly='pect al ab am',sidelunge='grac al obe',ham='bf bfs st sm',shin='ta edl ehl ft ehb edb',invert='fl fb',calf='gas plant',calfbent='sol tp',calftoe='fdl fhl',plantar='fdb adm fdm lum fhb')
if os.environ.get('LEG'):
    def hlset(k,m):return {i for q in STR3.get(k,'').split() for i in ids(PN,m.mus,LM[q][0]+('|iliotibial tract' if q=='tfl' else ''))}
    L_=((-1,.12,.25),(0,-.02,.0))
    CAMA.update({'lunge':((-.75,.10,1),(0,.0,0),1.3,.85),'kneechest':((-1,-.05,-.2),(0,.12,-.08),1.0,1.75),'addx':((-.8,-.35,-.1),(-.02,.12,-.05),.8,1.5),'hipir':((-.25,-1,.25),(0,.02,.05),.75,1.2),'itb':((-1,.06,.35),(0,-.1,0),1.4,.6),'butterfly':((.1,.55,1),(0,.05,.15),.75,1.4),'sidelunge':((.1,.05,1),(-.08,-.3,0),1.15,1.1),'shin':((-1,.12,.5),(0,-.5,-.25),.95,1.0),'invert':((-.45,-.45,1),(-.03,.02,.25),.72,1.2),'calf':((-.75,.05,-.8),(0,-.45,0),1.1,.8),'calfbent':((-.75,.05,-.8),(0,-.45,0),1.1,.8),'calftoe':((.9,.05,-.6),(0,-.5,0),1.05,.8)})
    HIDE.update(kneechest='x$^',fig4='right gluteus maximus|right tensor',addx='x$^',hipir='right gluteus maximus|right (semi|biceps|long head)|right gluteus medius',itb='right gluteus maximus$x',butterfly='right sartorius|left sartorius|rectus abd|rectus femoris',calfbent='right .*gastrocnemius|gastrocnemius',calftoe='right .*gastrocnemius|right soleus|right plantaris|calcaneal',plantar='plantar aponeurosis',sidelunge='right sartorius',ham='x$^')
if os.environ.get('TRUNK'):
    import trunkmus as TM
    def hlset(k,m):
        al=list(m.mus)+[i for i in getattr(m,'X',{}) if PN[i]['kind']=='muscle' or PN[i]['src']=='drawn'];return {i for q in TM.STR4.get(k,'').split() for i in TM.ids(PN,al,TM.LM[q][0]) if not(k=='neckside' and q=='trap' and 'descending' not in PN[i]['name'].lower())}
    N_=((-.25,.05,-1),(0,.50,0),.62,1.05)
    CAMA.update({'neckside':((-.7,.05,-.7),(0,.52,0),.55,1.05),'neckfwd':((-.45,.25,-1),(0,.50,.03),.55,1.05),'neckrot':((-1,.05,-.6),(-.01,.60,0),.34,1.05),'levsc':((-.45,.2,-1),(-.03,.50,.02),.55,1.05),'scal':((-.55,.05,1),(-.03,.53,.02),.50,1.05),'neckext':((-.6,-.05,1),(-.01,.53,.05),.50,1.05),'chin':((-.55,.0,-1),(0,.62,0),.34,1.05),
    'twist':((-.15,.1,-1),(0,.35,0),.85,1.0),'pec':((.1,.05,1),(-.08,.36,0),.9,1.05),'cross':((-.75,.12,-.8),(0,.38,0),.85,1.1),'sidebend':((-.6,.05,-1),(.02,.22,0),1.35,.85),'tri':((-1,.1,-.45),(-.05,.45,0),.85,1.0),'bic':((-1,.1,.55),(-.05,.25,-.05),.95,.95),'hbb':((-.35,.35,-1),(-.05,.38,0),.80,1.05),'child':((-.7,1,-.2),(0,.05,.25),.80,1.7),'cobra':((-.8,-.05,1),(0,.10,.0),.95,1.3)})
    HIDE.update(neckside='platysma$x',neckfwd='right trapezius|right splenius|part of right trap',neckrot='trapezius|spleni|spinalis cap|longissimus cap|sternocleido|rhomboid|levator scap',levsc='part of right trap',scal='platysma|omohyoid',neckext='platysma|right sternocleido|sternocleidomastoid',chin='trapezius|splenius|semispinalis cap|longissimus cap|sternocleido|spinalis cap',twist='trapezius',cross='trapezius',pec='x$^',sidebend='trapezius',bic='right .*pectoralis major|pectoralis major|deltoid',hbb='trapezius|part of right deltoid',child='trapezius|latissimus|rhomboid|serratus posterior|part of right deltoid|thoracolumbar',cobra='x$^')
if os.environ.get('FORE'):
    import foremus as FM
    def hlset(k,m):
        al=list(m.mus)+[i for i in getattr(m,'X',{}) if PN[i]['kind']=='muscle'];return {i for q in FM.STR5.get(k,'').split() for i in FM.ids(PN,al,FM.LM[q][0])}
    CAMA.update({'sup':((-.35,1,.25),(-.17,.15,.14),.42,1.0),'pron':((-1,.3,-.1),(-.17,.13,.16),.42,1.0)})
    HIDE.update(sup='carpi|palmaris|superficialis|brachioradialis|digitorum|digiti',pron='carpi|brachioradialis|extensor dig|anconeus')
def main(k,mode,h,sm):
    bpy.ops.wm.read_factory_settings(use_empty=True);key=k;pk='map' if k=='mapb' else k
    m=(Skin if mode=='s' else Anat)();build(pk,m);d,off,vh,asp=CAM[k] if mode=='s' else CAMA.get(k,CAM[k]);hd=HIDE.get(k)
    ground=[]
    if mode=='s':
        V=m.verts(CUR.get(pk));FV=[f for i,f in enumerate(F) if i not in m.hide];fv,ff=compact(V,[[a for a,_ in f] for f in FV]);ob=add('skin',fv,ff,skinmat(),1,[VT[t] for f in FV for _,t in f]);tint(ob,compact(m.V,[[a for a,_ in f] for f in FV])[0],m);o=add('shorts',m.shortv(V),m.shorts,mat((.06,.10,.17),.85));sm_=o.modifiers.new('d','DISPLACE');sm_.strength=.007;sm_.mid_level=0;s2=o.modifiers.new('t','SOLIDIFY');s2.thickness=.004
        lo=fv[:,1].min();mz=fv[:,2].max();allv=fv;np.savez(f'/tmp/rb/{k}_s.npz',V=V)
    else:
        hs=hlset(pk,m);M={0:mat((.42,.12,.10),.45,.05),1:mat((.05,.35,.80),.4,.05),2:mat((.80,.73,.58),.5)};acc=[]
        ex=[];X_=getattr(m,'X',{})
        for i in X_:
            q=PN[i]
            if re.search('(?i)cremaster|perineal|urethral',i):continue # shown only on their own page
            if q['kind']=='bone' or q['kind']=='muscle' and not re.search('(?i)sheath|septum|retinac',i) or re.search('(?i)^patellar lig|linea alba',i) or mode=='f' and q['kind']=='fascia' or q['src']=='drawn':ex.append(i)
        M[3]=mat((.72,.70,.62),.35,.05);M[3].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.8;M[4]=mat((.85,.83,.78),.4);M[5]=mat((.05,.6,.25),.4)
        for i in list(m.bones)+m.mus+ex:
            if (os.environ.get('TRUNK') or os.environ.get('FORE')) and PN[i].get('src')=='drawn' and i not in hs:continue # TRUNK_DRAWN
            if i in X_:
                v=m.verts(i);acc.append(v);q=PN[i]
                if hd and q['kind'] in('muscle','fascia') and re.search(hd,q['name'].lower()):continue
                add(i,v,m.F[i],M[1 if i in hs else 4 if q['kind']=='joint' else 2 if q['kind']=='bone' else 3 if q['kind']=='fascia' else 4 if q['kind']=='joint' or 'alba' in i else 5 if q['src']=='drawn' else 0]);continue
            if hd and i in m.mus and re.search(hd,PN[i]['name'].lower()):continue
            v=m.verts(i);acc.append(v);add(i,v,m.F[i],M[2 if i in m.bones else 1 if i in hs else 0])
        allv=np.concatenate(acc);lo=allv[:,1].min();mz=allv[:,2].max()
    G=(.62,.65,.69);NL=mode=='s' or not(os.environ.get('LEG') or os.environ.get('TRUNK') or os.environ.get('FORE'))
    if NL and ((mode=='s' or pk not in('kneechest','fig4','ham','lunge')) and pk in('kneechest','fig4','ham','lunge','calf','calfbent','quad') or mode=='s' and pk in('addx','hipir','butterfly','sidelunge','itb','calftoe','shin','child','sidebend','cobra','heelup','wallsit','bridge')):box((-.55,lo-.03,-1.15),(.55,lo,1.0),G)
    if mode=='s' and pk in('kneechest','fig4','ham','addx','hipir'):
        hv=fv[(np.abs(fv[:,0])<.09)&(fv[:,2]<m.pos['shoulder.R'][2]-.09)];z0=hv[:,2].min();hy=hv[:,1].min()+.012
        o=box((-.19,lo,z0-.03),(.19,hy,z0+.21),(.93,.94,.95));b_=o.modifiers.new('b','BEVEL');b_.width=min(.03,(hy-lo)*.45);b_.segments=6
    if NL and (pk in('calf','calfbent') or pk in('quad','calftoe','shin') and mode=='s'):box((-.45,lo,mz-.004),(.45,lo+1.75,mz+.035),(.72,.75,.78))
    if mode=='s' and pk=='heelup':box((-.45,lo,mz-.004),(.45,lo+1.75,mz+.035),(.72,.75,.78))
    if mode=='s' and pk=='wallsit':zb=allv[:,2].min();box((-.45,lo,zb-.05),(.45,lo+1.55,zb+.006),(.72,.75,.78))
    if mode=='s' and pk=='itb':box((m.pos['wrist.L'][0]+.03,lo,-.6),(m.pos['wrist.L'][0]+.09,lo+1.75,.5),(.72,.75,.78))
    if mode=='s' and pk=='shin':
        t=ap(m.S['toes.R'],m.J['toe.R']);q=fv[(np.linalg.norm(fv[:,[0,2]]-t[[0,2]],axis=1)<.07)&(fv[:,1]<t[1]+.05)];y0=q[:,1].min()+.003;box((-.30,y0-.05,t[2]-.28),(.05,y0,t[2]+.10),(.62,.65,.69))
        for x in(-.27,.02):
            for z in(t[2]-.25,t[2]+.07):box((x-.015,lo,z-.015),(x+.015,y0-.05,z+.015),(.45,.48,.52))
    if mode=='s' and pk=='calftoe':
        t=ap(m.S['foot.R'],m.J['toe.R']);box((t[0]-.055,lo,t[2]+.012),(t[0]+.055,lo+.028,t[2]+.075),(.80,.82,.85))
    GL=[]
    if pk=='pec' and mode=='s':
        e=m.pos['elbow.R'];w=m.pos['wrist.R'];z=max(e[2],w[2])+.045;box((e[0]-.06,-1.0,z),(e[0]+.07,1.05,z+.10),(.60,.68,.76),.4)
    if pk=='hbb' and mode=='s':
        a=ap(m.S['hand.R'],m.J['wrist.R'])+m.S['hand.R'][:3,:3]@(m.HAND['R'][:,0]*.075);b=ap(m.S['hand.L'],m.J['wrist.L'])+m.S['hand.L'][:3,:3]@(m.HAND['L'][:,0]*.075);tw=n(b-a);sd=n(np.cross(tw,Z))*.022;bk=np.array([0,0,-.012]);v=[];N_=14
        for i in range(N_+1):
            t=-.22+1.32*i/N_;p=a+(b-a)*t+np.array([0,0,-.03*math.sin(math.pi*np.clip(t,0,1))]);v+=[p-sd+bk,p+sd+bk,p+sd-bk*.0,p-sd]
        fs=[]
        for i in range(N_):
            q=4*i;fs+=[(q+j,q+(j+1)%4,q+4+(j+1)%4,q+4+j) for j in range(4)]
        add('towel',np.array(v),fs,mat((.85,.55,.30),.9))
    if mode=='s' and pk in('neckside','neckfwd','twist','plantar','invert','neckrot','levsc','scal','neckext','chin'):
        hp=m.pos['hip.R'][1]-(.10 if mode=='s' else .095);box((-.24,hp-.05,-.2),(.24,hp,.24),(.62,.65,.69))
    print(k,mode,'miss %.3f'%m.miss)
    res=(int(h*asp),h);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=sm;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='Standard'
    d=n(np.array(d,float));tg=np.array(off)*(1.0);tg=tg if mode=='s' else tg*1.03;vh=vh if mode=='s' else vh*1.03
    cam=bw(tg+d*6);c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.ortho_scale=vh*max(1,asp);c.clip_end=50;T=Vector(bw(tg));co.location=cam;co.rotation_euler=(T-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.45
    cv=(Vector(cam)-T).normalized();r=Vector((0,0,1)).cross(cv).normalized();u=cv.cross(r)
    for q,e,a in((cv*.7-r*.8+u*.9,2.3,.25),(cv*.6+r+u*.1,.7,.6),(-cv+u*.6,.9,.4)):
        l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=a;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(-q).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/tmp/rb/{k}_{mode}.png';sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    for a in sys.argv[3:]:
        k,md=a.split(':');main(k,md,int(sys.argv[1]),int(sys.argv[2]))
