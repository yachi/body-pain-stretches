"""Phase 7 tendon pictures: tendon blue, its muscle red, in the model's rest pose. python tend.py samples key,key"""
import sys;SM_=int(sys.argv[1]);KS_=sys.argv[2].split(',') if len(sys.argv)>2 else None;sys.argv=['x','1','fro']
src=open('/tmp/b/loc6.py').read();pre,body=src.split("if __name__=='__main__':\n");exec(pre)
from scipy.spatial import cKDTree as KD
YB=lambda k:np.asarray(M[k]['v'],float)
bn=lambda rx:np.concatenate([YB(k) for k in M if M[k]['kind']=='bone' and k.endswith('.r') and re.search('(?i)'+rx,k)])
PA=bn('^patella');CA=bn('^calcaneus');HU=bn('^humerus');
top=lambda mm:lambda v:v[:,1]>v[:,1].max()-mm/1000
bot=lambda mm:lambda v:v[:,1]<v[:,1].min()+mm/1000
near=lambda B,mm:(lambda v,t=KD(B):t.query(v)[0]<mm/1000)
below=lambda y:lambda v:v[:,1]<y
allv=lambda v:np.ones(len(v),bool);none=lambda v:np.zeros(len(v),bool)
D.update(bm=(.8,.05,-.6),fm=(.7,.05,.7),lb=(-1,.05,-.25),lf=(-1,.05,.35),mf=(1,.05,.3),lt=(-.8,.55,-.35),lft=(-.7,.45,.6))
T={ # key: (parts [(muscle regex, blue selector)], views, pad, hide)
'ach':([('^Calcaneal tendon',allv),('gastrocnemius|^Soleus',none)],['b','l'],.05,''),
'pat':([('^Patellar ligament',allv),('^Rectus femoris|^Vastus (med|lat|int)',lambda v:v[:,1]<PA[:,1].min()+.008)],['f','l'],.05,''),
'qt':([('^Rectus femoris|^Vastus (med|lat|int)',lambda v:(v[:,1]<PA[:,1].max()+.055)&(v[:,1]>PA[:,1].max()-.012)&(abs(v[:,0]-PA[:,0].mean())<.026)&(v[:,2]>PA[:,2].mean()-.02))],['f','l'],.05,''),
'hamp':([('^Long head of biceps f|^Semitendin|^Semimembr',top(70))],['b','bl'],.06,''),
'glut':([('^Gluteus medius|^Gluteus minimus',bot(38))],['l','bl'],.08,'humer|radius|ulna|carp|phalan|scaph|lunat|triq|pisi|hamat|capit|trapez|sesam|rib|costal'),
'tp':([('^Tibialis posterior',lambda v:v[:,1]<CA[:,1].max()+.07)],['m','bm'],.03,''),
'fib':([('^Fibularis longus|^Fibularis brevis',lambda v:v[:,1]<CA[:,1].max()+.06)],['l','bl'],.03,''),
'cuff':([('^Supraspinatus|^Infraspinatus|^Teres minor',lambda v,t=KD(HU):t.query(v)[0]<.007),('^Subscapularis',lambda v,t=KD(HU):t.query(v)[0]<.007)],['bl','lft'],.05,'(?i)rib|costal|vertebra|sternum'),
'bic':([('^Long head of biceps b',top(130)),('^Short head of biceps b',none)],['f','fl'],.04,''),
'te':([('^Extensor carpi radialis brevis|^Extensor digitorum( muscle)?\\.|xtensor digiti minimi|umeral head of extensor carpi ulnaris',top(45))],['lf','lb'],.035,''),
'ge':([('^Flexor carpi radialis|^Palmaris longus|head of pronator teres|^Pronator teres|^Flexor carpi ulnaris|^Humeral head of flexor carpi ulnaris|umer\\w* head of flexor digitorum superf',top(45))],['mf','f'],.035,''),
'dq':([('^Abductor pollicis longus|^Extensor pollicis brevis',bot(75))],['lf','lb'],.04,''),
'ecu':([('xtensor carpi ulnaris',bot(75))],['bm','b'],.04,''),
'trig':([('lexor digitorum (superf|prof)|^Flexor pollicis longus',lambda v:v[:,1]<HW)],['f','fm'],.02,'')}
hb=bn('metacarpal');HW=hb[:,1].min()+.02 if 0 else np.quantile(bn('third metacarpal')[:,1],.35)
def go(k):
    parts,views,pad,hide=T[k];hide=hide and '(?i)'+hide;bpy.ops.wm.read_factory_settings(use_empty=True)
    g=dict(globals());exec('\n'.join(x[4:] for x in body.split("    B={}")[0].split('\n')),g);mb,mu=g['mb'],g['mu'];rd=mat((.50,.16,.13),.5)
    bl=[];us=[]
    for rx,sel in parts:
        for q,o in M.items():
            if not re.search(rx,q) or q.endswith('.l') or o['kind'] not in('muscle','tendon') and 'Patellar' not in q or 'sheath' in q:continue
            us.append(q);v,f=clean(o);s=sel(v);F_=np.array(f,dtype=object) if len(set(map(len,f)))>1 else np.array(f);m=np.array([s[list(x)].mean()>.5 for x in f])
            for mk,mt in((m,mu),(~m,rd)):
                if mk.any():add(('b' if mt is mu else 'r')+q,v,[list(map(int,x)) for x in F_[mk]],mt)
            if s.any():bl.append(v[s])
    print(k,us,flush=True);bv=np.concatenate(bl);lo,hi=bv.min(0)-pad,bv.max(0)+pad;C=(lo+hi)/2;rad=np.linalg.norm(hi-lo)*.9
    for q,o in M.items():
        if o['kind']!='bone' or q.endswith('.l') or hide and re.search(hide,q):continue
        v,f=clean(o)
        if (v.min(0)<C+rad).all() and (v.max(0)>C-rad).all():
            if C[0]<-.12 and C[1]<1.25 and re.search('(?i)hip|rib|vertebra|sacr|femur|costal',q) and k in('te','ge','dq','ecu','trig'):continue
            add(q,v,f,mb)
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM_;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=420,560
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.55
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50;Ls=[]
    for e,a in((2.3,.25),(.7,.6),(.9,.4)):l_=bpy.data.lights.new('s','SUN');l_.energy=e;l_.angle=a;o=bpy.data.objects.new('s',l_);bpy.context.collection.objects.link(o);Ls.append(o)
    for j,vn in enumerate(views):
        d=n(np.array(D[vn],float));zz=n(bw(d));xx=n(np.cross(bw(np.array([0,1.,0])),zz));R=np.stack([xx,np.cross(zz,xx),zz],1);co.location=Vector(bw(C+d*3));co.rotation_euler=Matrix(R.tolist()).to_euler()
        cr=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]);p=(bw(cr)-bw(C))@R;c.ortho_scale=max(np.ptp(p[:,1]),np.ptp(p[:,0])*560/420)
        cv=Vector(zz);u=Vector(R[:,1]);r=Vector(R[:,0])
        for o,q_ in zip(Ls,(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
        sc.render.filepath=f'/tmp/rb/loc_t{k}_{j}.png';bpy.ops.render.render(write_still=True)
for k in KS_ or T:go(k)
