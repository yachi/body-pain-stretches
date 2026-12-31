"""Location pictures: bones + one blue muscle, two views side by side. zatlas.py loc.py samples key,key"""
import sys;SM=int(sys.argv[1]);KS=sys.argv[2].split(',')
from ren import *
from legmus import *
V=dict(f=(.12,.05,1),b=(-.12,.08,-1),l=(-1,.05,.12),m=(1,.05,.1),s=(.12,-1,.12),t=(.0,1,.35),fl=(-.75,.05,.7),bl=(-.7,.12,-.75),fm=(.65,.05,.75),bm=(.55,0,-.85))
VW={**{k:('f','l') for k in('iliacus','psoasmaj','sart','rf','vl','vi','vm','tfl','ta','edl','ehl','ft')},**{k:('b','l') for k in('gmax','gmed','gmin','bf','bfs','st','sm','gas','sol','plant','pop','tp','fdl','fhl','piri','sgem','igem','obi')},'qf':('b','bm'),**{k:('f','b') for k in('obe','pect','al','ab','am')},'grac':('f','bm'),**{k:('l','b') for k in('fl','fb')},**{k:('t','l') for k in('ehb','edb','di')},**{k:('s','m') for k in('abh','fhb','adh','fdb','qp','lum','pi')},**{k:('s','l') for k in('adm','fdm')}}
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);m=Anat();build('stand',m);mb=mat((.80,.73,.58),.5);mu=mat((.05,.35,.80),.4,.05);X_=getattr(m,'X',{});ob={};BP=[];PT=[]
    seg=lambda g:g.split('.')[0]
    for i,g in m.bones.items():
        c=m.verts(i)
        if g.endswith('.L') or not(seg(g) in('pelvis','thigh','shank','foot','toes','patella') or re.fullmatch(r'L\d',g)):
            if not(PN[i]['name'].lower().startswith('left hip') or 'sacrum' in PN[i]['name'].lower() or 'coccy' in PN[i]['name'].lower()):continue
        ob[i]=add(i,c,m.F[i],mb);BP.append((i,c,g))
    for i in X_:
        if PN[i]['kind']=='bone' and re.search('(?i)patella|sesamoid',i) and 'left' not in PN[i]['name'].lower() and not i.endswith('.l'):
            o=add(i,m.verts(i),m.F[i],mb)
            if 'atella' in i:PT.append(o)
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=420,560;sc.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.45
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50;Ls=[]
    for e,a in((2.3,.25),(.7,.6),(.9,.4)):
        l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=a;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);Ls.append(o)
    allb=np.concatenate([c_ for _,c_,g in BP])
    for k in KS:
        I=ids(PN,m.mus,'biceps femoris' if k=='bf' else LM[k][0]);os_=[add(i,m.verts(i),m.F[i],mu) for i in I];mv=np.concatenate([m.verts(i) for i in I]);foot=VW[k][0] in 'st'
        if k in('piri','sgem','igem','obi','qf','obe','gmed','gmin'):pad=.10
        elif foot:pad=.05
        else:pad=.06
        lo,hi=mv.min(0)-pad,mv.max(0)+pad
        if foot:
            fb=np.concatenate([c_ for _,c_,g in BP if seg(g) in('foot','toes')]);lo,hi=np.minimum(lo+pad,fb.min(0)-.01),np.maximum(hi-pad,fb.max(0)+.01)
        print(k,[PN[i]['name'] for i in I],flush=True)
        for j,vn in enumerate(VW[k]):
            d=n(np.array(V[vn],float));tg=(lo+hi)/2;cam=bw(tg+d*6);T=Vector(bw(tg));up=np.array([0,0,1.]) if vn=='s' else np.array([0,0,-1.]) if vn=='t' else Y
            from mathutils import Matrix
            zz=n(bw(d));xx=n(np.cross(bw(up),zz));M=np.stack([xx,np.cross(zz,xx),zz],1);co.location=cam;co.rotation_euler=Matrix(M.tolist()).to_euler()
            for i,c_,g in BP:ob[i].hide_render=vn=='s' and seg(g) not in('foot','toes')
            for o in PT:o.hide_render=vn=='s'
            cr=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]);p=(bw(cr)-np.array(T))@M;ex=np.ptp(p[:,0]),np.ptp(p[:,1]);c.ortho_scale=max(ex[1],ex[0]*560/420)
            cv=(Vector(cam)-T).normalized();u=Vector(M[:,1]);r=Vector(M[:,0])
            for o,q_ in zip(Ls,(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
            sc.render.filepath=f'/tmp/rb/loc_{k}_{j}.png';bpy.ops.render.render(write_still=True)
        for o in os_:bpy.data.objects.remove(o)
