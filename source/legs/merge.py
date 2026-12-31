"""Merged base = Z-Anatomy (both sides) + the muscles only BodyParts3D has, warped onto its skeleton. CC BY-SA 4.0."""
import contextlib,io,re,pickle,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import runpy;h=runpy.run_path('zwarp.py',run_name='x')
g=h['g'];f=h['f'];T=h['T'];R,s,t=h['R'],h['s'],h['t'];Q=g['Q'];A=g['A'];part=g['part'];M={}
def kind(k,c):
    c=' '.join(c).lower();n=k.lower()
    if re.search('fascia|aponeuro',n) and 'tensor fasc' not in n:return 'fascia'
    if re.search('retinacul|sheath|tendon|bursa',n):return 'tendon' if 'bursa' not in n else 'bursa'
    return {'1':'bone','3':'joint','4':'muscle'}.get(c[:1])
sel=[]
for k,(v,F,c,m) in g['O'].items():
    if re.search(r'\.(or|ol|er|el|e\dr|e\dl|o\dr|o\dl|t|j|s|i|g)$',k):continue
    if not kind(k,c) or re.search('(?i)nerve|artery|vein|^line|plane|node',k):continue
    k=re.sub(r'^(Ascending|Descending)(?= part of trapezius)',lambda q:{'Ascending':'Descending','Descending':'Ascending'}[q[0]],k) # the source file has these two names swapped
    M[k]=dict(v=(v@Q.T@(s*R).T+t).astype('f4'),f=F,kind=kind(k,c),src='Z-Anatomy')
print({c for x in g['O'].values() for c in x[2] if re.search('musc|skel|bone|joint|fasc',c,re.I)}.__len__())
bone=T(np.concatenate([z@(s*R).T+t for _,_,_,z in g['bones']]))
want='semispinalis capitis|cervical intertransvers|levator veli|tensor veli|uvula|salpingophar|vocalis|(second|third|fourth) lumbrical of (right|left) foot|palmar interossei of (right|left) hand'
for p in A['parts']:
    n=p['name']
    if p['system'] in('muscular','respiratory','digestive','connective') and re.search(want,n,re.I) and not re.search('nerve|arter|vein|mucosa',n,re.I):
        v,i=part(p);w=v+f(v);side='.l' if v[:,0].mean()>.004 else '.r' if v[:,0].mean()<-.004 else '';key=re.sub(r'\b(left|right) ','',n,flags=re.I).capitalize()+side
        mv=np.linalg.norm(w-v,axis=1).max()*1e3;ed=lambda a:np.linalg.norm(a[i[:,0]]-a[i[:,1]],axis=1);r=ed(w)/np.maximum(ed(v),1e-6)
        if 'vocalis' in key.lower():side='.l' if v[:,0].mean()>0 else '.r';key='Vocalis'+side
        if 'palmar inteross' in key.lower():key='Palmar interossei muscles'+side;M.pop(key,None) # Z-Anatomy only has the little finger one
        while key in M:key+='+'
        M[key]=dict(v=w.astype('f4'),f=i,kind='muscle',src='BodyParts3D warped');sel.append((key,round(mv,1),round(float(np.percentile(r,1)),2),round(float(np.percentile(r,99)),2),round(float(bone.query(v)[0].min()*1e3),1),round(float(bone.query(w)[0].min()*1e3),1)))
print(len(M));print('name, max move mm, stretch p1, p99, gap to bone before/after')
for x in sel:print(x)
pickle.dump(M,open('/tmp/za/merged.pkl','wb'))
