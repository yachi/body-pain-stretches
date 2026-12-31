"""Phase 8 fascia pictures: fascia see-through blue over red muscles; lines = whole body, line muscles coloured. python fasc.py samples key,key"""
import sys;SM_=int(sys.argv[1]);KS_=sys.argv[2].split(',') if len(sys.argv)>2 else None;sys.argv=['x','1','fro']
src=open('/tmp/b/loc6.py').read();pre,body=src.split("if __name__=='__main__':\n");exec(pre)
D.update(bm=(.8,.05,-.6),fm=(.7,.05,.7),lb=(-1,.05,-.25),lf=(-1,.05,.35),mf=(1,.05,.3),fl3=(-.4,.05,1),bl3=(-.45,.05,-1),sole=(0,-1,-.12),sm=(.75,-.75,.1),bu=(-.3,.1,-1))
R_='rib|costal|sternum|manub|xiph'
F={ # key: (fascia regex, muscle regex, views, bones hidden, opacity)
'plant':('^Plantar aponeurosis','^Flexor digitorum brevis|^Abductor hallucis|^Abductor digiti minimi of foot',['sole','sm'],'',.62),
'crural':('^Crural fascia','gastrocnemius|^Soleus|^Tibialis ant|^Fibularis l|^Fibularis b|^Extensor digitorum longus|^Extensor hallucis l|^Calcaneal tendon',['fl','bl'],'',.5),
'pop':('^Popliteal fascia','gastrocnemius|^Plantaris|^Popliteus|^Long head of biceps f|^Short head of biceps f|^Semitend|^Semimem',['b','bl'],'',.7),
'lata':('^Fascia lata','^Rectus femoris|^Vastus|^Adductor (long|mag)|^Gracilis|^Sartorius|biceps f|^Semitend|^Semimem|^Gluteus max',['fl','bl'],'HAND',.5),
'itt':('^Iliotibial tract','^Tensor fasc|^Gluteus max|^Vastus lat',['l','fl'],'HAND',.95),
'ankret':('retinaculum of ankle|fibular retinac','^Tibialis (ant|post)|^Extensor (dig|hal)\\w+ longus|^Fibularis l|^Fibularis b|^Flexor (dig|hal)\\w+ longus',['fl','bm'],'',.95),
'pirif':('^Piriformis fascia','^Piriformis',['b','bl'],'HAND',.6),
'tlf':('layer of thoracolumbar','^Iliocostalis (lumb|thor)|^Longissimus thor|^Quadratus lumb',['b','bl'],'HAND',.62),
'abd':('^Investing abdominal','^Rectus abdominis|^External (abdominal )?oblique',['f','fl'],'HAND',.5),
'transv':('^Transversalis fascia','^Transversus abdominis.*l$',['f','fl'],'HAND|'+R_,.6),
'iliop':('^Iliopsoas fascia','^Psoas major|^Iliacus',['f','fl'],'HAND|'+R_,.55),
'diaph':('^Diaphragmatic fascia','iaphragm',['f','fl'],'HAND',.55),
'pect':('^Pectoral fascia','^(Clavicular|Sternocostal|Abdominal).*pectoralis major|^Pectoralis major',['f','fl'],'HAND',.5),
'clavi':('^Clavipectoral','^Pectoralis minor|^Subclavius',['f','fl'],'HAND',.55),
'delt':('^Deltoid fascia','deltoid',['fl','bl'],R_,.5),
'brach':('^Brachial fascia','biceps b|^Brachialis|triceps b|^Coracobr',['fl','bl'],R_,.5),
'ante':('^Antebrachial fascia','arpi|digitorum (sup|prof)|^Extensor digitorum( muscle)?\\.|^Brachiorad|^Palmaris longus|pollicis longus|^Pronator|pronator teres',['f','b'],'hip|femur|sacr|vertebra|rib',.45),
'dors':('^Dorsal fascia of hand','^Extensor digitorum( muscle)?\\.|^Extensor pollicis|dorsal interosse\\w+( muscle)? of hand|^Dorsal inter',['b','bl'],'femur|hip',.55),
'palm':('^Palmar aponeurosis','^Palmaris longus|thenar|^Abductor pollicis brev|^Flexor pollicis brev|^Abductor digiti minimi of hand|lexor digitorum superf',['f','fm'],'femur|hip',.7),
'wrret':('retinaculum of wrist','lexor digitorum (superf|prof)|^Flexor pollicis longus|^Extensor digitorum( muscle)?\\.|^Extensor pollicis longus|^Extensor carpi rad',['f','b'],'femur|hip',.95),
'cerv':('^Superficial investing cervical','^Sternocl|ternocleido|trapezius',['f','l'],'HAND',.55),
'gal':('^Epicranial apon','(?i)^(frontal|occipital) (belly|part)|occipitofront|^Frontalis|^Occipitalis',['l','ft'],'vertebra|clav|scap|rib|stern',.75),
'temp':('^Superficial layer of temporal','^Temporal(is)?',['l','fl'],'vertebra|clav|scap|rib|stern',.55),
'mass':('^Masseteric fascia','asseter',['l','fl'],'vertebra|clav|scap|rib|stern',.6)}
HAND='humer|radius|ulna|carpal|phalan|scaph|lunat|triq|pisi|hamat|capit|trapez|sesam'
X_='.r';O_='.l';BO=''
A={ # line: (list of (regex, sides), views)
'sbl':([('^Plantar apon|gastrocnemius|^Calcaneal tendon|^Long head of biceps f|^Semitend|^Semimem|^Sacrotuberous|^Iliocostalis|^Longissimus|^Spinalis|^Epicranial','rl')],['b','bl3']),
'bfl':([('^Latissimus','r'),('^Posterior layer of thoracol','rl'),('^Gluteus max|^Vastus lat','l')],['b','bl3']),
'ffl':([('pectoralis major|^Pectoralis major|^Rectus abd','r'),('^Adductor longus','l')],['f','fl3']),
'spl':([('^Splenius','r'),('^Rhomboid|^Serratus ant|^External (abdominal )?obl','l'),('^Internal (abdominal )?obl|^Tensor fasc|^Iliotibial|^Tibialis ant|^Fibularis long|biceps f','r')],['f','b']),
'lat':([('^Fibularis (long|brev)|^Iliotibial|^Tensor fasc|^Gluteus max|obli?que? (muscle )?of abd|^External (abdominal )?obl|^Internal (abdominal )?obl|ntercostal|ternocleido|^Splenius','r')],['l','fl3']),
'sfl':([('^Tibialis ant|^Extensor (dig|hal)\\w+ longus|^Rectus femoris|^Vastus|^Patellar lig|^Rectus abd|ternocleido','rl')],['f','fl3']),
'dfl':([('^Tibialis post|^Flexor (dig|hal)\\w+ longus|^Adductor (long|brev|mag|min)|^Psoas maj|^Iliacus|iaphragm|^Scalen|scalene|^Longus (colli|cap)','rl')],['f','fl3']),
'arv':([('pectoralis major|^Pectoralis major|biceps b|lexor carpi ulnaris|^Brachiorad|^Supinator','r')],['f','fl']),
'arl':([('trapezius|deltoid|^Brachialis|^Brachiorad','r')],['l','bl']),
'ard':([('^Latissimus|^Teres minor|^Infrasp|triceps b|^Anconeus|xtensor carpi ulnaris','r')],['b','bl'])}
def setup(k):
    bpy.ops.wm.read_factory_settings(use_empty=True);g=dict(globals());exec('\n'.join(x[4:] for x in body.split("    B={}")[0].split('\n')),g);return g['mb']
def scene(C,lo,hi,views,k,rx,ry):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=SM_;sc.cycles.use_denoising=True;sc.cycles.transparent_max_bounces=30;sc.render.film_transparent=True;sc.view_settings.view_transform='Standard';sc.render.resolution_x,sc.render.resolution_y=rx,ry
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.55
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.clip_end=50;Ls=[]
    for e,a in((2.3,.25),(.7,.6),(.9,.4)):l_=bpy.data.lights.new('s','SUN');l_.energy=e;l_.angle=a;o=bpy.data.objects.new('s',l_);bpy.context.collection.objects.link(o);Ls.append(o)
    for j,vn in enumerate(views):
        d=n(np.array(D[vn],float));up=np.array([0,1.,0]) if abs(d[1])<.9 else np.array([0,0,1.]);zz=n(bw(d));xx=n(np.cross(bw(up),zz));R=np.stack([xx,np.cross(zz,xx),zz],1);co.location=Vector(bw(C+d*3));co.rotation_euler=Matrix(R.tolist()).to_euler()
        cr=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])]);p=(bw(cr)-bw(C))@R;m=max(np.ptp(p[:,1])*max(rx/ry,1),np.ptp(p[:,0])*max(ry/rx,1),np.ptp(p[:,1]) if ry>=rx else 0);c.ortho_scale=m
        cv=Vector(zz);u=Vector(R[:,1]);r=Vector(R[:,0])
        for o,q_ in zip(Ls,(cv*.7-r*.8+u*.9,cv*.6+r+u*.1,-cv+u*.6)):o.rotation_euler=(-q_).to_track_quat('-Z','Y').to_euler()
        sc.render.filepath=f'/tmp/rb/loc_f{k}_{j}.png';bpy.ops.render.render(write_still=True)
def fas(k):
    frx,mrx,views,hide,al=F[k];hide=hide.replace('HAND',HAND);mb=setup(k);rd=mat((.52,.17,.14),.5);bl=mat((.05,.35,.80),.45);bl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al
    fv=[];us=[];mid=k in('tlf','abd','transv','diaph','pect','cerv','gal')
    for q,o in M.items():
        if q.endswith('.l') and not mid:continue
        if re.search(frx,q):v,f=clean(o);ob=add('F'+q,v,f,bl);ob=ob or bpy.data.objects.get('F'+q);fv.append(v);us.append('F:'+q)
        elif o['kind'] in('muscle','tendon') and re.search(mrx,q) and 'sheath' not in q:add('r'+q,*clean(o),rd);us.append(q)
    print(k,us,flush=True);bv=np.concatenate(fv);pad=.03;lo,hi=bv.min(0)-pad,bv.max(0)+pad;C=(lo+hi)/2;rad=np.linalg.norm(hi-lo)*.75
    for q,o in M.items():
        if o['kind']!='bone' or hide and re.search('(?i)'+hide,q) or q.endswith('.l') and not mid and not re.search('(?i)hip|rib|clav',q):continue
        v,f=clean(o)
        if (v.min(0)<C+rad).all() and (v.max(0)>C-rad).all():add(q,v,f,mb)
    scene(C,lo,hi,views,k,420,560)
def lin(k):
    parts,views=A[k];mb=setup(k);bl=mat((.05,.35,.80),.45);us=[]
    arm=k[:2]=='ar';lv=[]
    for rx,sd in parts:
        for q,o in M.items():
            if o['kind'] not in('muscle','tendon','fascia','joint') or 'sheath' in q or 'bursa' in q.lower() or not re.search(rx,q):continue
            if q[-2:] in('.r','.l') and q[-1] not in sd:continue
            if o['kind']=='joint' and not re.search('Patellar lig|Sacrotub',q):continue
            v,f=clean(o);add('L'+q,v,f,bl);lv.append(v);us.append(q)
    print(k,len(us),us,flush=True)
    al=[]
    for q,o in M.items():
        if o['kind']!='bone' or arm and q.endswith('.l') and re.search('(?i)'+HAND,q):continue
        v,f=clean(o);add(q,v,f,mb);al.append(v)
    bv=np.concatenate(lv if arm else al);lo,hi=bv.min(0)-.03,bv.max(0)+.03;C=(lo+hi)/2;scene(C,lo,hi,views,k,420 if arm else 420,560 if arm else 900)
for k in KS_ or [*F,*A]:(fas if k in F else lin)(k)
