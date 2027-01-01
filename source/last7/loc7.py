"""Pictures of the last 7 muscles (rest pose). python loc7.py samples key,key"""
import sys;AR=sys.argv[1:];sys.argv=['x',AR[0]]
exec(open('/tmp/b/fasc.py').read().split("for k in KS_ or")[0])
M.update({q:dict(o) for q,o in pickle.load(open('/tmp/za/drawn.pkl','rb')).items()})
D.update(pu=(0,-1,.1),pf=(-.35,-.45,1),fp=(0,.05,1),sm=(.5,.05,1))
RI='rib|costal|sternum|manub|xiph'
K={'pmi':('^Psoas minor',['f','fl'],.05,'HAND|'+RI,None),'agen':('^Articularis genus',['f','l'],.07,'HAND',None),'subs':('^Subcostales',['f','sm'],.06,'HAND|sternum|manub|xiph|clav|scap|costal cart',.012),'pbr':('^Palmaris brevis',['f','fm'],.055,'femur|hip|sacr|vert|rib',None),
'stp':('^Superficial transverse per',['pu','pf'],.045,'HAND|femur',None),'isc':('^Ischiocav',['pu','pf'],.045,'HAND|femur',None),'bsp':('^Bulbospong',['pu','pf'],.045,'HAND|femur',None)}
for k in AR[1].split(',') if len(AR)>1 else K:
    rx,views,pad,hide,cut=K[k];hide=hide.replace('HAND',HAND);mb=setup(k);bl=mat((.05,.35,.80),.4,.05);pel=k in('stp','isc','bsp','pmi','subs')
    V=[]
    for q,o in M.items():
        if re.search(rx,q) and not q.endswith('.l'):v,f=clean(o);add('m'+q,v,f,bl);V.append(v);print(k,q)
    v=np.concatenate(V);lo,hi=v.min(0)-pad,v.max(0)+pad;C=(lo+hi)/2;rad=np.linalg.norm(hi-lo)*.8
    if k=='agen':lo[1]=.405;lo[0]-=.0;C=(lo+hi)/2;rad=.2
    if k in('stp','isc','bsp'):lo[0],hi[0]=-.062,.03;C=(lo+hi)/2
    for q,o in M.items():
        if o['kind']!='bone' or re.search('(?i)'+hide,q) or q.endswith('.l') and not pel:continue
        v,f=clean(o)
        if (v.min(0)<C+rad).all() and (v.max(0)>C-rad).all():add(q,v,f,mb)
    if cut is not None:
        # clip everything in front of the plane z=cut (view from the front)
        _r=bpy.ops.render.render
        for j,vn in enumerate(views):
            d=n(np.array(D[vn],float));src_=scene
            bpy.app.handlers.render_pre.clear()
            def pre(s,*a,d=d):s.camera.data.clip_start=max(.01,3*1-((np.array([0,0,cut-.03])-C)@d))
            bpy.app.handlers.render_pre.append(pre)
            scene(C,lo,hi,[vn],k,420,560)
            import os;os.replace(f'/tmp/rb/loc_f{k}_0.png',f'/tmp/rb/loc_f{k}_{j}_.png')
            for o in list(bpy.data.objects):
                if o.type in('CAMERA','LIGHT'):bpy.data.objects.remove(o)
        for j in(0,1):os.replace(f'/tmp/rb/loc_f{k}_{j}_.png',f'/tmp/rb/loc_f{k}_{j}.png')
        bpy.app.handlers.render_pre.clear()
    else:scene(C,lo,hi,views,k,420,560)
