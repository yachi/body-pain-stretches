"""Phase 6 location pictures, in the model's rest pose. python loc6.py samples key,key"""
import sys,re,pickle,numpy as np;sys.path.insert(0,'/tmp/b');SM=int(sys.argv[1]);KS=sys.argv[2].split(',')
from ren import add,mat,bw,bpy,Vector,n
from mathutils import Matrix
from headmus import *
M=pickle.load(open('/tmp/za/merged.pkl','rb'));Z=pickle.load(open('/tmp/za/z.pkl','rb'))
for q_,o_ in pickle.load(open('/tmp/za/drawn.pkl','rb')).items():
    if q_ not in M:M[q_]=dict(o_,kind='muscle') if isinstance(o_,dict) else dict(v=o_[0],f=o_[1],kind='muscle')
_f=np.load('/tmp/za/fit.npz');_Q=np.array([[1,0,0],[0,0,1],[0,-1,0.]])
for q_ in list(Z):
    if len(Z[q_][0]):Z[q_]=(Z[q_][0]@_Q.T@(_f['s']*_f['R']).T+_f['t'],Z[q_][1])
D=dict(f=(0,.03,1),b=(0,.05,-1),l=(-1,.03,.05),m=(1,.03,.05),fl=(-.75,.08,.7),bl=(-.75,.08,-.75),t=(0,1,.12),u=(-.15,-1,-.15),fu=(-.35,-.6,.8),ft=(-.35,.8,.65),eb=(-.35,.05,-1),em=(.55,.05,-.85),ef=(-.75,.0,.65),
pt=(0,1,.35),pm=(1,.1,.05),pu=(0,-1,.1),pf=(-.35,-.45,1),pb=(-.3,-.35,-1))
MAND=re.compile('(?i)^mandible|^lower ')
NOT=re.compile('(?i)vertebra|atlas|axis|hyoid|cartilage|manubrium|clavicle|rib|coccyx|sacrum|hip')
def clean(o):
    a,b=(o['v'],o['f']) if isinstance(o,dict) else (o[0],o[1]);a=np.asarray(a,float);b=np.asarray([list(x)[:3] for x in b]) if len(set(map(len,b)))==1 and len(b[0])==3 else b
    if isinstance(b,np.ndarray):
        q=a-a.mean(0);vol=np.einsum('ij,ij->i',q[b[:,0]],np.cross(q[b[:,1]],q[b[:,2]])).sum()
        if vol<0:b=b[:,::-1]
    return a,[list(map(int,x)) for x in b]
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);mb=mat((.80,.73,.58),.5);mu=mat((.05,.35,.80),.4,.05)
    nt=mb.node_tree;ou=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0];pr=nt.nodes['Principled BSDF'];ge=nt.nodes.new('ShaderNodeNewGeometry');em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(.60,.40,.31,1);em.inputs[1].default_value=1;mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(ge.outputs['Backfacing'],mx.inputs[0]);nt.links.new(pr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2])
    lp=nt.nodes.new('ShaderNodeLightPath');ma=nt.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY';nt.links.new(ge.outputs['Backfacing'],ma.inputs[0]);nt.links.new(lp.outputs['Is Camera Ray'],ma.inputs[1]);nt.links.new(ma.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[0],ou.inputs[0])
    def gm(c,a):
        m=mat(c,.5);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a;return m
    gh=gm((.80,.73,.58),.28);tg=gm((.85,.45,.42),.35);sc_=mat((.92,.92,.90),.3);er=gm((.85,.62,.50),1)
    earn=[k for k in Z if k.endswith('.r') and re.search('(?i)^(helix|antihelix|tragus|antitragus|crus of helix|crura of antihelix|lobule of auricle|concha of auricle|scapha|triangular fossa|cavity of concha|cymba|eminentia|anterior notch of auricle|intertragic|apex of auricle|auricular tubercle|auricle|spine of helix|tail of helix)',k)]
    B={}
    pel=KS[0] in PEL
    for k_,o in M.items():
        if o['kind']!='bone' and not(o['kind']=='joint' and pel and re.search('(?i)pubic symph|interpubic|sacrococ',k_)):continue
        c=np.asarray(o['v']).mean(0)
        if (pel and .74<c[1]<1.12 and abs(c[0])<.2 or not pel and c[1]>1.30 and abs(c[0])<.12):v_,f_=clean(o);B[k_]=(add(k_,v_,f_,mb),v_)
    EX={}
    def ext(k_):
        if k_ not in EX:
            if k_=='EAR':EX[k_]=[add(q,*clean(Z[q]),er) for q in earn if len(Z[q][1])]
            else:EX[k_]=[add('x'+k_,*clean(Z[k_]),sc_ if 'Sclera' in k_ else mb if k_=='Epiglottis' else tg)]
        return EX[k_]
    if '-v' in sys.argv:print(earn,len(B))
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM;sc.cycles.use_denoising=True;sc.cycles.transparent_max_bounces=40;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=420,560;sc.render.use_persistent_data=True
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.55
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50;Ls=[]
    for e,a in((2.3,.25),(.7,.6),(.9,.4)):
        l_=bpy.data.lights.new('s','SUN');l_.energy=e;l_.angle=a;o=bpy.data.objects.new('s',l_);bpy.context.collection.objects.link(o);Ls.append(o)
    for k in KS:
        rx,VS=LM[k];I=[q for q,o in M.items() if re.search(rx,q) and not q.endswith('.l') and o['kind']=='muscle']
        if not I:print('NONE',k,flush=True);continue
        os_=[add('mu'+q,*clean(M[q]),mu) for q in I];mv=np.concatenate([np.asarray(M[q]['v'],float) for q in I]);size=np.ptp(mv,0).max()
        print(k,I,'%.0f mm'%(size*1000),flush=True)
        for j,s in enumerate(VS):
            pad=s['pad'] or (.045 if pel else .02 if 'skull' in s['hide'] else .035 if size<.1 else .02)
            lo,hi=mv.min(0)-pad,mv.max(0)+pad;d=n(np.array(D[s['d']],float));T_=(lo+hi)/2
            if s['cut']=='mid':d=np.array([1,.0,.0]);T_=T_.copy()
            dist=2.;cs=.01;near=(mv@d).max()
            if s['cut']=='mid':cs=dist-(max(.0006,near+.0006)-T_@d)
            elif s['cut']:cs=dist-(near+(.004 if s['cut']=='near' else .003)-T_@d)
            c.clip_start=max(.001,cs)
            s=dict(s,hide=s['hide']+'|'*bool(s['hide'])+'vertebra|atlas|axis|manubrium|clavicle|\\brib\\b') if s['d'] in('t','u','ft','eb','em','ef') and not pel or k in EARS else s;sk='skull' in s['hide'];al='SKALL' in s['hide'];h=re.compile('(?i)'+(s['hide'].replace('|skull','').replace('SKALL','.*') or '$^'));g=re.compile('(?i)'+(s['ghost'] or '$^'))
            for q,(o,v_) in B.items():
                keep=al and re.search('(?i)malleus|incus|stapes',q) and k in('tty','sta')
                o.hide_render=bool(h.search(q) and not keep or sk and not NOT.search(q) or s['cut']=='mid' and q.endswith('.l'));o.visible_shadow=o.visible_diffuse=not s['cut'];o.data.materials[0]=gh if g.search(q) else mb
            for q in EX:
                for o in EX[q]:o.hide_render=True
            for q in s['extra']:
                for o in ext(q):o.hide_render=False
            up=np.array([0,0,1.]) if s['d'] in('t','pt','ft') and abs(d[1])>.9 else np.array([0,0,1.]) if s['d'] in('u','pu') else np.array([0,1.,0])
            tgt=Vector(bw(T_));zz=n(bw(d));xx=n(np.cross(bw(up),zz));R=np.stack([xx,np.cross(zz,xx),zz],1);co.location=Vector(bw(T_+d*dist));co.rotation_euler=Matrix(R.tolist()).to_euler()
            cr=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]);p=(bw(cr)-np.array(tgt))@R;ex=np.ptp(p[:,0]),np.ptp(p[:,1]);c.ortho_scale=max(ex[1],ex[0]*560/420)
            cv=Vector(zz);u=Vector(R[:,1]);r=Vector(R[:,0])
            for o,q_ in zip(Ls,(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
            sc.render.filepath=f'/tmp/rb/loc_{k}_{j}.png';bpy.ops.render.render(write_still=True)
        for o in os_:bpy.data.objects.remove(o)
