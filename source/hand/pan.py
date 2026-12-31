import sys;sys.path.insert(0,'/tmp/sc')
from arm import *
import arm as AM
from bp import part,A
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def lights(cam,target):
    sc=bpy.context.scene
    cv=(Vector(cam)-Vector(target)).normalized();r=Vector((0,0,1)).cross(cv).normalized();u=cv.cross(r)
    for d,e,a in((cv*.7-r*.8+u*.9,2.3,.25),(cv*.6+r+u*.1,.7,.6),(-cv+u*.6,.9,.4)):
        l=bpy.data.lights.new('s','SUN');l.energy=e;l.angle=a;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
def shoot(cam,target,scale,res,out,samples=20):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=samples;sc.cycles.use_denoising=True;sc.render.film_transparent=True
    sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='Standard'
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co;c.type='ORTHO';c.ortho_scale=scale;c.clip_end=200
    co.location=cam;co.rotation_euler=(Vector(target)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(1,1,1,1);b.inputs[1].default_value=.42
    lights(cam,target);sc.render.filepath=out;sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
def project(p,cam,target,scale,res):
    f=n(np.array(target,float)-np.array(cam,float));r=n(np.cross(f,[0,0,1]));u=np.cross(r,f);d=np.array(p)-np.array(target);k=max(res)/scale
    return [float(res[0]/2+d@r*k),float(res[1]/2-d@u*k)]
NEUT=np.array([[1,0,0],[0,0,-1],[0,1,0]],float) # thumb up: radial Y->Z, dorsal Z->-Y
def smooth(x,a,b):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def handframe(J,s):
    f=n(J['finger3-1.'+s]);l=J['finger2-1.'+s]-J['finger5-1.'+s];l=n(l-f*(l@f));d=np.cross(f,l) if s=='R' else np.cross(l,f)
    return f,l,d
def place(J,s,F,D):
    """rotation taking hand frame -> finger dir F, dorsal D"""
    f,l,d=handframe(J,s);F=n(np.array(F,float));D=np.array(D,float);D=n(D-F*(D@F));L=np.cross(D,F) if s=='R' else np.cross(F,D)
    return np.stack([F,L,D],1)@np.stack([f,l,d])
# ---- real anatomy (BodyParts3D)
PN={p['id']:p for p in A['parts']}
BONES=['FJ3349','FJ3391']+[p['id'] for p in A['parts'] if p['system']=='skeletal' and 'right' in p['name'].lower() and p['bounds'][0][1]<.89 and p['bounds'][0][1]>.7 and p['bounds'][1][0]<-.21 and any(k in p['name'].lower() for k in('metacarp','phalanx','capit','hamate','lunate','pisif','scaph','trapez','triquet'))]
MUS=['FJ1466','FJ1470','FJ1471','FJ1472','FJ1473','FJ1474','FJ1475','FJ1481','FJ1482','FJ1483','FJ1484','FJ1485','FJ1487','FJ1489','FJ1490','FJ1491','FJ1492','FJ1493','FJ1494','FJ1495','FJ1496','FJ1497','FJ1498','FJ1499','FJ1501','FJ1502','FJ1503','FJ1509','FJ1510','FJ1511','FJ1514','FJ1515','FJ1516','FJ1517','FJ1518']
def cen(i):return part(PN[i])[0].mean(0)
def bpframe():
    u=part(PN['FJ3391'])[0];r=part(PN['FJ3349'])[0]
    el=np.r_[u[u[:,1]>u[:,1].max()-.03],r[r[:,1]>r[:,1].max()-.02]].mean(0)
    w=(cen('FJ3374')+cen('FJ3361'))/2
    X=n(w-el);l=cen('FJ3352')-cen('FJ3358');l=n(l-X*(l@X));d=np.cross(X,l)
    if (cen('FJ3382')-w)@d>0:d=-d
    return w,np.stack([X,l,d]),np.linalg.norm(w-el)
Wc,Bf,bl=bpframe();SC=2.4615/bl
def bpverts(i,ext,rad):
    v,f=part(PN[i]);p=(v-Wc)@Bf.T*SC
    hd=((cen('FJ3354')-Wc)@Bf.T);a0=math.degrees(math.atan2(hd[2],hd[0]));b0=math.degrees(math.atan2(hd[1],hd[0]))
    t=smooth(p[:,0],-.22,.12)
    R=lambda k:rot(np.array([0,-1.,0]),(ext-a0)*k)@rot(np.array([0,0,1.]),(rad-b0)*k)
    if i in BONES and i not in('FJ3349','FJ3391'):t[:]=1.
    if i in('FJ3349','FJ3391'):t[:]=0.
    ks=np.linspace(0,1,21);out=np.zeros_like(p);q=np.stack([p@R(k).T for k in ks]);j=np.clip((t*20).astype(int),0,19);a=(t*20-j)[:,None];ix=np.arange(len(p))
    return q[j,ix]*(1-a)+q[j+1,ix]*a,f
def bpmat(c,ro=.45):
    m=bpy.data.materials.new('m');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=ro;p.inputs['Subsurface Weight'].default_value=.08;p.inputs['Subsurface Radius'].default_value=(.05,.02,.01);return m
COL={'ecr':(.10,.50,.16),'m':(.42,.12,.10),'b':(.80,.73,.58),'ecu':(1,.42,.02),'fcu':(.05,.35,.80),'flx':(.05,.35,.80)}
FLX=['FJ1473','FJ1518','FJ1475','FJ1499','FJ1496','FJ1502','FJ1497','FJ1498']
def anatomy(T,ext,rad,hl):
    """hl dict id->colour key"""
    M={k:bpmat(c) for k,c in COL.items()}
    for i in BONES+MUS:
        v,f=bpverts(i,ext,rad);v=(T[:3,:3]@v.T).T+T[:3,3]
        me=bpy.data.meshes.new(i);me.from_pydata(v.tolist(),[],f.tolist());me.materials.append(M[hl.get(i,'b' if i in BONES else 'm')])
        for p in me.polygons:p.use_smooth=True
        o=bpy.data.objects.new(i,me);bpy.context.collection.objects.link(o)
ECU=['FJ1472','FJ1517'];FCU=['FJ1473','FJ1518']
def hlmask(rest,fl,side):
    t=rest[:,0]/fl;a=smooth(t,-1,-.75)*(1-smooth(t,-.35,-.1));z=rest[:,2]
    return .55*a*(smooth(-z,-.05,.2) if side=='palm' else smooth(z,-.05,.2))
def contact(PH,fcH,PT,fcT,dirn,gap=.015,start=1.5):
    """move helper mesh along dirn from -start until nearest gap; returns offset"""
    tris=lambda fc:[[a for a,_ in f] for f in fc]
    bv=BVHTree.FromPolygons([Vector(p) for p in PT],tris(fcT));d=np.array(dirn,float);d/=np.linalg.norm(d)
    use=sorted({a for f in fcH for a,_ in f});best=1e9
    for a in use:
        h=bv.ray_cast(Vector(PH[a]-d*start),Vector(d))
        if h[0] is not None:best=min(best,h[3])
    return d*(best-start-gap)

ECR=['FJ1489','FJ1490']
