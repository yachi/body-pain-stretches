"""Location pictures: bones + one blue muscle, two views side by side. zatlas.py loct.py samples key,key"""
import sys;SM=int(sys.argv[1]);KS=sys.argv[2].split(',')
from ren import *
from trunkmus import *
import pickle,bp
V=dict(f=(.12,.05,1),b=(-.12,.08,-1),l=(-1,.05,.12),m=(1,.05,.1),s=(.12,-1,.12),t=(.0,1,.35),fl=(-.75,.05,.7),bl=(-.7,.12,-.75),fm=(.65,.05,.75),bm=(.55,0,-.85))
V.update(fu=(-.35,-.45,1),bu=(-.3,.25,-1),lu=(-1,-.3,.45),fd=(-.3,.6,1),sm=(.35,.05,1))
FB=('f','fl');BL=('b','bl');FL=('f','l')
VW={**{k:FB for k in('lcol','lcap','sca','scm_','scmd','sthy','omo','stth','thhy','pmaj','pmin','subc','rabd','pyr','eo','io','tra','trt','crem')},'subs':('f','sm'),**{k:('l','fu') for k in('dig','styh','mylo')},'geni':('fu','lu'),'rant':('fu','lu'),'rlat':('fu','bl'),
**{k:BL for k in('scp','trap','lat','rmaj','rmin','lev','spi','sps','rpma','rpmi','osup','oinf','icl','ict','icc','lot','loc','loca','spt','spc','spca','splca','splco','mul','set','sec','seca','rot','isc','ist','isl','itc','itt','itl','lec','ql','inf','tmin','tmaj','tric','acub','anc')},
'sera':('l','fl'),'exi':FL,'ini':FL,'inn':FL,'dia':('f','bu'),'del':('l','b'),'sup':('b','t'),'bic':FB,'cora':FB,'brac':FB}
NECK=set('lcol lcap rant rlat sca scm_ scp scmd dig styh mylo geni sthy omo stth thhy rpma rpmi osup oinf'.split())
# bones taken away so a deep muscle can be seen
OFF={**{k:'mandible|hyoid|thyroid|cricoid|maxilla|manubrium|clavicle|palatine|vomer|teeth|tooth|incisor|molar|canine|concha' for k in('lcol','lcap','rant')},'rlat':'mandible|hyoid','geni':'x$^','subs':'rib|costal|clavicle|sternum|xiphoid|thoracic|manubrium','trt':'sternum|manubrium|xiphoid|costal cartilage'}
OFFT={**{k:'剷走咗下巴骨同胸骨' for k in('lcol','lcap','rant')},'rlat':'剷走咗下巴骨','subs':'剷走咗肋骨同胸骨','trt':'剷走咗胸骨同肋軟骨'}
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);m=Anat();build('stand',m);mb=mat((.80,.73,.58),.5);mu=mat((.05,.35,.80),.4,.05);X_=getattr(m,'X',{});ob={};BP=[];PT=[]
    seg=lambda g:g.split('.')[0]
    for i,g in m.bones.items():
        c=m.verts(i)
        if seg(g) in('shank','foot','toes','hand','patella') or g in('uarm.L','larm.L','radius.L') or seg(g)=='thigh' and g.endswith('.L'):continue
        ob[i]=add(i,c,m.F[i],mb);BP.append((i,c,g))
    for i in X_:
        if PN[i]['kind']=='bone' and not re.search('(?i)patella|sesamoid',i) and re.search('(?i)hyoid bone|thyroid cart|cricoid|teeth|tooth|incisor|molar|canine|concha|vomer|palatine',i):
            c=m.verts(i);ob[i]=add(i,c,m.F[i],mb);BP.append((i,c,'C4'))
    al=list(m.mus)+[i for i in X_ if PN[i]['kind']=='muscle' or PN[i]['src']=='drawn'];RAW=pickle.load(open('/tmp/za/merged.pkl','rb'))
    def dia():# the diaphragm is not in the posing set: carry it with the lower ribs and spine
        A,B_=[],[]
        for i,c,g in BP:
            if g in('T7','T8','T9','T10','T11','T12','L1','L2') and len(bp.part(dict(id=i))[0])==len(c):A.append(np.asarray(bp.part(dict(id=i))[0],float));B_.append(c)
        A=np.concatenate(A);B_=np.concatenate(B_);H=np.c_[A,np.ones(len(A))];Q=np.linalg.lstsq(H,B_,rcond=None)[0];print('diaphragm fit error mm',1000*np.abs(H@Q-B_).max());D=RAW['Diaphragm'];return np.c_[D['v'],np.ones(len(D['v']))]@Q,D['f']
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=420,560;sc.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.45
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50;Ls=[]
    for e,a in((2.3,.25),(.7,.6),(.9,.4)):
        l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=a;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);Ls.append(o)
    allb=np.concatenate([c_ for _,c_,g in BP])
    for k in KS:
        if k=='dia':dv,df=dia();I=[];os_=[add('dia',dv,df,mu)];mv=dv
        else:I=ids(PN,al,LM[k][0]);I=[i for i in I if 'membrane' not in PN[i]['name'].lower()];os_=[add(i,m.verts(i),m.F[i],mu) for i in I];mv=np.concatenate([m.verts(i) for i in I])
        ext=np.ptp(mv,0).max();pad=.05 if k in NECK else .06 if ext>.12 else .075
        lo,hi=mv.min(0)-pad,mv.max(0)+pad;hd=OFF.get(k)
        print(k,[PN[i]['name'] for i in I],flush=True)
        for j,vn in enumerate(VW[k]):
            d=n(np.array(V[vn],float));tg=(lo+hi)/2;cam=bw(tg+d*6);T=Vector(bw(tg));up=np.array([0,0,1.]) if vn=='s' else np.array([0,0,-1.]) if vn=='t' else Y
            from mathutils import Matrix
            zz=n(bw(d));xx=n(np.cross(bw(up),zz));M=np.stack([xx,np.cross(zz,xx),zz],1);co.location=cam;co.rotation_euler=Matrix(M.tolist()).to_euler()
            for i,c_,g in BP:ob[i].hide_render=bool(hd and re.search(hd,(PN[i]['name']+' '+i).lower())) or k=='sera' and g=='clav.R'
            cr=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]);p=(bw(cr)-np.array(T))@M;ex=np.ptp(p[:,0]),np.ptp(p[:,1]);c.ortho_scale=max(ex[1],ex[0]*560/420)
            cv=(Vector(cam)-T).normalized();u=Vector(M[:,1]);r=Vector(M[:,0])
            for o,q_ in zip(Ls,(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
            sc.render.filepath=f'/tmp/rb/loc_{k}_{j}.png';bpy.ops.render.render(write_still=True)
        for o in os_:bpy.data.objects.remove(o)
