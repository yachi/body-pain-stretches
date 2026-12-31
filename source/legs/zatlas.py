"""Presents the merged Z-Anatomy model through the same interface as bp.py, so the posing and checks run unchanged.
Run: python zatlas.py <script.py> args..."""
import sys,types,re,pickle;sys.path[:0]=['/tmp/sc','/tmp/b']
import bp as B0,numpy as np
OD='First Second Third Fourth Fifth Sixth Seventh Eighth Ninth Tenth Eleventh Twelfth'.split()
def key(s):
    s=s.lower();m=re.match(r'vertebra ([ctl])(\d+)$',s)
    if m:s=f"{OD[int(m[2])-1]} {dict(c='cervical',t='thoracic',l='lumbar')[m[1]]} vertebra".lower()
    return re.sub(r'[^a-z0-9]+',' ',re.sub(r'\b(muscle|bone)\b','',s)).strip()
P={}
for p in B0.A['parts']:
    x=(p['bounds'][0][0]+p['bounds'][1][0])/2;sd='l' if x>.004 else 'r' if x<-.004 else 'm';P.setdefault((key(re.sub(r'\b(left|right)\b','',p['name'].lower())),sd),[]).append(p)
M=pickle.load(open('/tmp/za/merged.pkl','rb'));parts=[];ME={};un=[]
for n,o in M.items():
    if o['kind'] not in('bone','muscle','tendon') and not re.search('(?i)disc|iliotibial',n):continue
    if n=='Diaphragm' or not len(o['f']) or re.search('(?i)sheath|septum|interpubic|articular disc|tarsus',n):continue
    r=re.match(r'(.*)\.([rl])$',n);b,s=(r[1],r[2]) if r else (n,'m');q=P.get((key(b),s),[]);ds=re.match(r'(?i).*disc.*?([CTL])(\d+)',n)
    if len(q)==1:i,nm=q[0]['id'],q[0]['name'];sd={'r':'Right ','l':'Left ','m':''}[s];nm=nm if not sd or sd.strip().lower() in nm.lower() else sd+nm[0].lower()+nm[1:]
    else:i='Z:'+n;nm={'r':'Right ','l':'Left ','m':''}[s]+(b[0].lower()+b[1:] if s!='m' else key(b).capitalize() if b.startswith('Vertebra ') else b);un.append((o['kind'],nm))
    nm={'Atlas (C1)':'Atlas','Axis (C2)':'Axis'}.get(nm,nm);nm=re.sub('finger of foot','toe',nm);nm=nm.replace('sesamoid bones of','sesamoid bone of')
    for a,j,z in(('scapular spinal part of deltoid','FJ1513','Spinal part of right deltoid'),('sternocostal head of pectoralis major','FJ1464','Sternocostal part of right pectoralis major')):
        if a in nm:i,nm=(j,z) if s=='r' else (j+'M',z.replace('right','left'))
    if ds:nm=f"Intervertebral disk of {OD[int(ds[2])-1].lower()} {dict(C='cervical',T='thoracic',L='lumbar')[ds[1].upper()]} vertebra"
    v=o['v'].astype(float);ME[i]=(v,np.asarray(o['f'])[:,[0,1,2]]);parts.append(dict(id=i,name=nm,system={'bone':'skeletal','muscle':'muscular'}.get(o['kind'],'connective') if not ds else 'skeletal',bounds=[v.min(0).tolist(),v.max(0).tolist()]))
m=types.ModuleType('bp');m.A={'parts':parts};m.part=lambda p:ME[p['id']];sys.modules['bp']=m
if __name__=='__main__':
    if len(sys.argv)<2:
        print(len(parts),'unmatched',len(un));print('BONES',[x for k,x in un if k=='bone' and not x.startswith('Left')]);print('MUS',[x for k,x in un if k!='bone' and not x.startswith('Left')]);print('DISC',[p['name'] for p in parts if 'disk' in p['name']])
        need=set(re.findall(r'FJ\d+M?',open('check_body.py').read()));print('missing ids',[(i,next((p['name'] for p in B0.A['parts'] if p['id']==i),'?')) for i in need if i not in ME])
    else:
        import runpy;sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')
