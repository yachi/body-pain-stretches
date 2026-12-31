import json,gzip,numpy as np,bpy,math,sys
from mathutils import Matrix
D='/tmp/pk/an/anny/data/mpfb2/'
def load():
    V=[];VT=[];F=[];G={};g=None
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):
            f=[tuple(int(y)-1 for y in x.split('/')[:2]) for x in l.split()[1:]]
            if g=='body':F.append(f)
            else:G.setdefault(g,set()).update(a for a,_ in f)
    V=np.array(V)
    for t in ['macrodetails/asian-male-young','macrodetails/universal-male-young-averagemuscle-averageweight']:
        for l in gzip.open(D+'targets/'+t+'.target.gz','rt'):
            p=l.split()
            if len(p)==4 and p[0][0]!='#':V[int(p[0])]+=[float(x) for x in p[1:]]
    return V,VT,F,G
V0,VT,F,G=load()
RIG=json.load(open(D+'rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG)
W=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def rot(ax,deg):
    ax=ax/np.linalg.norm(ax);a=math.radians(deg);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]])
    return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
n=lambda v:v/np.linalg.norm(v)
def head(b,e='head'):
    h=RIG[b][e]
    if h['strategy']=='CUBE':return V0[list(G[h['cube_name']])].mean(0)
    if h['strategy']=='MEAN':return V0[h['vertex_indices']].mean(0)
    return V0[h['vertex_index']]
def arm(S,pose):
    """pose: ext, rad (deg, wrist), elbow_ext, curl{finger:(a,b,c)}, spread{finger:deg}, thumb(tuple). Returns verts in frame: X elbow->wrist, Z dorsal, Y = Z x X; origin wrist"""
    s='.'+S
    el,wr=head('lowerarm01'+s),head('wrist'+s)
    X=n(wr-el);idx,pk=head('finger2-1'+s),head('finger5-1'+s)
    fd=n((head('finger3-1'+s)-wr));lat=n(idx-pk);lat=n(lat-fd*(lat@fd))   # radial
    dors=np.cross(fd,lat) if S=='R' else np.cross(lat,fd)
    # sign check: dorsal is opposite finger rest curl
    tip=head('finger3-3'+s,'tail')-head('finger3-1'+s)
    if tip@dors>0:dors=-dors
    names=[b for b in RIG if b.endswith(s) and any(k in b for k in('upperarm','lowerarm','wrist','finger','metacarpal'))]
    R={}
    # neutralise wrist so hand is in line with forearm
    v=np.cross(fd,X);ang=math.degrees(math.asin(min(1,np.linalg.norm(v))));N=rot(v,ang) if ang>.1 else np.eye(3)
    l2,d2=N@lat,N@dors
    e=rot(l2,1); up=1 if (e@X)@d2>0 else -1
    r=1 if (rot(d2,1)@X)@l2>0 else -1
    R['wrist'+s]=rot(l2,up*pose.get('ext',0))@rot(d2,r*pose.get('rad',0))@N
    c=pose.get('curl',{});sp=pose.get('spread',{})
    for f in '2345':
        for j,a in zip('123',c.get(f,c.get('all',(0,0,0)))):
            b=f'finger{f}-{j}'+s;t=(head(b,'tail')-head(b));ax=n(np.cross(dors,t)) # rotate
            if (rot(ax,1)@n(t))@dors>0:ax=-ax
            R[b]=rot(ax,a)
        b=f'finger{f}-1'+s
        if f in sp:
            q=rot(dors,sp[f]);
            if (rot(dors,1)@fd)@lat<0:q=q.T
            R[b]=q@R[b]
    if 'thumb' in pose:
        th=pose['thumb'];b='finger1-1'+s
        q=rot(fd,th[0]);q=q if (rot(fd,1)@lat)@dors<0 else q.T   # + = palmar abduction
        q2=rot(dors,th[1]);q2=q2 if (rot(dors,1)@fd)@lat>0 else q2.T # + = away radially
        R[b]=q@q2
        for j,a in zip('23',th[2:]):
            b=f'finger1-{j}'+s;t=head(b,'tail')-head(b);ax=n(np.cross(t,dors));ax=n(lat*0+dors)
            if (rot(ax,1)@n(t))@lat>0:ax=-ax
            R[b]=rot(ax,a)
    if pose.get('straight'):
        u=n(el-head('upperarm01'+s));v=np.cross(u,X);R['upperarm01'+s]=rot(v,math.degrees(math.asin(np.linalg.norm(v)))*pose['straight'])
    M={}
    def g(b):
        if b in M:return M[b]
        p=RIG[b]['parent'];P=np.eye(4) if (p not in names) else g(p)
        h=head(b);L=np.eye(4);L[:3,:3]=R.get(b,np.eye(3));L[:3,3]=h-L[:3,:3]@h
        if b.startswith('upperarm01') and 'straight' in pose: # pivot elbow
            L[:3,3]=el-L[:3,:3]@el
        M[b]=P@L;return M[b]
    for b in names:g(b)
    if pose.get('straight'):
        Ui=np.linalg.inv(M['upperarm01'+s])
        for b in names:
            if 'upperarm' not in b:M[b]=Ui@M[b]
    acc=np.zeros((len(V0),4,4));tw=np.zeros(len(V0))
    for b in names:
        for i,w in W[b]:acc[i]+=w*M[b];tw[i]+=w
    ok=tw>.6
    P=V0.copy();h=np.c_[V0,np.ones(len(V0))]
    P[ok]=np.einsum('nij,nj->ni',acc[ok]/tw[ok][:,None,None],h[ok])[:,:3]
    Zv=n(d2-X*(d2@X));B=np.stack([X,np.cross(Zv,X),Zv])
    q=lambda p:(p-wr)@B.T
    rest=q(V0);fl=np.linalg.norm(wr-el)
    fc=[f for f in F if all(ok[a] for a,_ in f)]
    J={b:q((M[b]@np.r_[head(b),1])[:3]) for b in names};J['tip3']=q((M['finger3-3'+s]@np.r_[head('finger3-3'+s,'tail'),1])[:3])
    lt=n(l2-X*(l2@X))
    return q(P),fc,rest,fl,J,float((B@lt)[1])
def mesh(name,P,fc,T,mat,hl=None):
    use=sorted({a for f in fc for a,_ in f});m={a:i for i,a in enumerate(use)}
    PP=(T[:3,:3]@P[use].T).T+T[:3,3]
    me=bpy.data.meshes.new(name);me.from_pydata(PP.tolist(),[],[[m[a] for a,_ in f] for f in fc])
    uv=me.uv_layers.new(name='UVMap');k=0
    for f in fc:
        for _,t in f:uv.data[k].uv=VT[t];k+=1
    ca=me.color_attributes.new('hl','FLOAT_COLOR','POINT')
    for i,a in enumerate(use):
        h=0 if hl is None else float(hl[a]);ca.data[i].color=(h,h,h,1)
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2
    me.materials.append(mat);return o
def skin(color=(.85,.12,.08)):
    m=bpy.data.materials.new('skin');m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];L=nt.links
    im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/tmp/tex/skin.jpg')
    ca=nt.nodes.new('ShaderNodeVertexColor');ca.layer_name='hl'
    mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['B'].default_value=(*color,1)
    L.new(ca.outputs['Color'],mx.inputs['Factor']);L.new(im.outputs['Color'],mx.inputs['A']);L.new(mx.outputs['Result'],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.48;p.inputs['Subsurface Weight'].default_value=.18;p.inputs['Subsurface Radius'].default_value=(.12,.04,.02);p.inputs['Subsurface Scale'].default_value=1
    t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=28;t.inputs['Detail'].default_value=6
    tc=nt.nodes.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],t.inputs['Vector'])
    b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.02
    L.new(t.outputs['Fac'],b.inputs['Height']);L.new(b.outputs['Normal'],p.inputs['Normal']);return m
def scene(cam,target,scale,res,out,samples=24,light=1):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=samples;sc.cycles.use_denoising=True
    sc.render.film_transparent=True;sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='Standard'
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);sc.camera=co
    from mathutils import Vector
    co.location=cam;co.rotation_euler=(Vector(target)-Vector(cam)).to_track_quat('-Z','Y').to_euler();c.type='ORTHO';c.ortho_scale=scale
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
    cv=Vector(cam)-Vector(target);cv.normalize();right=Vector((0,0,1)).cross(cv).normalized()
    for off,e,sz in((cv*5-right*6+Vector((0,0,9)),900,4),(cv*6+right*8+Vector((0,0,2)),260,6),(-cv*5+Vector((0,0,6)),400,5)):
        l=bpy.data.lights.new('l','AREA');l.energy=e*light;l.size=sz;lo=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(lo);lo.location=Vector(target)+off;lo.rotation_euler=(-off).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=out;sc.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def Tm(R=np.eye(3),t=(0,0,0)):
    T=np.eye(4);T[:3,:3]=R;T[:3,3]=t;return T
