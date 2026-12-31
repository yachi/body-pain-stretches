"""Phase 6 movement pictures: jaw, tongue, face, pelvic floor. python move6.py samples name.."""
import sys;NM=sys.argv[2:];SM=int(sys.argv[1]);sys.argv=['x','1','fro']
src=open('/tmp/b/loc6.py').read();pre,body=src.split("if __name__=='__main__':\n");exec(pre)
import jaw as J
from mathutils import Matrix
Tz=lambda k:np.asarray(Z[k][0],float)
def tong(p):# tongue pushed out: back stays on the hyoid, tip goes forward and a little down
    t=np.asarray(p,float);z0,z1=Tz('Tongue')[:,2].min(),Tz('Tongue')[:,2].max();u=np.clip((t[:,2]-z0-.004)/(z1-z0-.004),0,1);u=u*(.35+.65*np.clip((t[:,1]-1.525)/.015,0,1));s=u*u*(3-2*u)*.62+u*.38;r=t.copy();r[:,2]+=.030*s;r[:,1]+=-.013*s+.002*np.sin(np.pi*u);r[:,1]=np.where(True,t[:,1]+(r[:,1]-t[:,1]),0);return r
def run(name,view,cut,mus,mfn,jfn=None,ghost='',hide='',box_=None,size=(520,640),pel=False,tongue=None,both=True):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    g=dict(globals());code='\n'.join(x[4:] for x in body.split("    B={}")[0].split('\n'));exec(code,g);mb,mu,gh,tg=g['mb'],g['mu'],g['gh'],g['tg'];n0=mat((.55,.20,.17),.5)
    for k_,o in M.items():
        if o['kind']!='bone' and not(pel and re.search('(?i)pubic symph|interpubic|sacrococ',k_)):continue
        c=np.asarray(o['v']).mean(0)
        if not(pel and .74<c[1]<1.12 and abs(c[0])<.2 or not pel and c[1]>1.30 and abs(c[0])<.12):continue
        if hide and re.search('(?i)'+hide,k_) or cut and k_.endswith('.l'):continue
        v_,f_=clean(o)
        if jfn and MAND.search(k_):v_=jfn(v_)
        q=add(k_,v_,f_,gh if ghost and re.search('(?i)'+ghost,k_) else mb);q.visible_shadow=q.visible_diffuse=not cut
    for rx,mt in mus:
        for q,o in M.items():
            if o['kind']=='muscle' and re.search(rx,q) and not(cut and q.endswith('.l')):v_,f_=clean(o);add('m'+q,mfn(v_) if mfn else v_,f_,mu if mt else n0)
    if tongue is not None:
        wm=bpy.data.materials.new('w');wm.use_nodes=True;nt=wm.node_tree;e=nt.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,1,1,1);nt.links.new(e.outputs[0],[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
        q=add('back',np.array([[-.15,1.3,-.3],[-.15,1.3,.3],[-.15,1.8,.3],[-.15,1.8,-.3]]),[[0,1,2,3]],wm);q.visible_shadow=q.visible_diffuse=q.visible_glossy=False
    if tongue is not None:v_,f_=clean(Z['Tongue']);add('tongue',tongue(v_),f_,tg);v_,f_=clean(Z['Epiglottis']);add('ep',v_,f_,mb)
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.transparent_max_bounces=40;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=size
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.55
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50
    d=n(np.array(D[view],float)) if isinstance(view,str) else n(np.array(view,float));d=np.array([1.,0,0]) if cut else d;T_=np.array(box_[:3]);c.clip_start=2-(.0006-T_@d) if cut else .01
    zz=n(bw(d));xx=n(np.cross(bw(np.array([0,1.,0])),zz));R=np.stack([xx,np.cross(zz,xx),zz],1);co.location=Vector(bw(T_+d*2));co.rotation_euler=Matrix(R.tolist()).to_euler();c.ortho_scale=box_[3]
    cv=Vector(zz);u=Vector(R[:,1]);r=Vector(R[:,0])
    for (e,a),q_ in zip(((2.3,.25),(.7,.6),(.9,.4)),(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):
        l_=bpy.data.lights.new('s','SUN');l_.energy=e;l_.angle=a;o=bpy.data.objects.new('s',l_);bpy.context.collection.objects.link(o);o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'/tmp/rb/mv6_{name}.png';bpy.ops.render.render(write_still=True)
HD=(0,1.565,.02,.235);N_='vertebra T|rib|clavicle|manubrium|scapula'
CH=[('part of masseter|Temporalis',1)];CHF=lambda T:(lambda v:J.bend(v,T))
Jo,Js,Jt=J.opened(),J.side(),J.opened(13,.004,.003)
FR=[('^Frontalis|^Procerus|^Corrugator',1),('orbicularis oculi|^Zygomat|^Orbicularis oris|^Bucin|^Levator (labii|anguli|naso)|^Nasalis|^Depressor|^Mentalis|^Risorius',0)]
CK=[('^Zygomat|^Orbicularis oris|^Bucin|^Levator (labii|anguli|naso)|^Risorius|^Depressor (ang|lab)|^Mentalis',1),('orbicularis oculi|^Nasalis|^Frontalis|^Procerus|^Corrugator',0)]
TG=[('^Superior longitudinal muscle|^Inferior longitudinal muscle|^Styloglossus|^Palatoglossus',1)]
def tm(T):return lambda v:tong(v)
SC=dict(jaw_0=dict(view='l',cut=0,mus=CH,mfn=None,box_=HD,hide=N_),jaw_1=dict(view='l',cut=0,mus=CH,mfn=CHF(Jo),jfn=Jo,box_=HD,hide=N_),
side_0=dict(view='f',cut=0,mus=CH[:1],mfn=None,box_=HD,hide=N_),side_1=dict(view='f',cut=0,mus=CH[:1],mfn=CHF(Js),jfn=Js,box_=HD,hide=N_),
tong_0=dict(view='m',cut=1,mus=TG,mfn=None,jfn=Jt,tongue=lambda v:v,box_=(0,1.535,.045,.15),hide=N_),tong_1=dict(view='m',cut=1,mus=TG,mfn=tong,jfn=Jt,tongue=tong,box_=(0,1.535,.045,.15),hide=N_),
face_0=dict(view=(-.45,.03,1),cut=0,mus=FR,mfn=None,box_=HD,hide=N_),cheek_0=dict(view=(-.75,.03,.8),cut=0,mus=CK,mfn=None,box_=HD,hide=N_),
pf_0=dict(view='m',cut=1,mus=[('^Iliococ|^Pubococ|^Pubo-anal|^Coccyg',1)],mfn=None,box_=(0,.90,-.02,.26),pel=True))
for k in NM or SC:run(k,**SC[k])
