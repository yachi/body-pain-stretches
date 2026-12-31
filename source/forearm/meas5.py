"""Length change of each forearm/hand muscle in every stretch, finger-level hand model (BodyParts3D). % against a relaxed straight hand."""
import sys;sys.path.insert(0,'/tmp/w')
from moves import *
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as CC
NM={'ptH':['FJ1474'],'fcr':['FJ1496'],'pl':['FJ1502'],'fcu':['FJ1473','FJ1518'],'fds':['FJ1475','FJ1499'],'fdp':['FJ1497'],'fpl':['FJ1498'],'ecrl':['FJ1490'],'ecrb':['FJ1489'],'ed':['FJ1492'],'edm':['FJ1491'],'ecu':['FJ1472','FJ1517'],'ei':['FJ1493'],'epl':['FJ1495'],'apl':['FJ1484'],'epb':['FJ1494'],'apb':['FJ1483'],'fpb':['FJ1514'],'op':['FJ1501'],'adp':['FJ1481','FJ1515'],'adm':['FJ1466'],'fdm':['FJ1470'],'odm':['FJ1482'],'lum':['FJ1510'],'di':['FJ1509'],'pi':['FJ1511']}
Z=dict(ab={'all':(10,10,10)},th=(8,5,5,5));F18={'all':(18,18,10)};FST={'all':(75,85,45)}
PO={'flex':(62,0,{'all':(-5,0,0)},(8,12,0,0)),'ext':(-60,0,F18,(5,-5,5,5)),'efist':(-50,0,FST,(10,0,20,20)),'L':(0,0,P_['L']['ab'],P_['L']['th']),'open':(0,0,P_['open']['ab'],P_['open']['th']),'hook':(0,0,{'all':G['hook']},(15,5,0,0)),'fist':(0,0,{'all':G['fist']},(10,15,0,0)),'opp5':(0,0,O['opp5'][0],O['opp5'][1])}
def spr(k):return P_[k].get('spread') if k in P_ else None
def comps(i):
    v,f=part(PN[i]);r=bpverts(i,0,0)[0];_,l=CC(coo_matrix((np.ones(len(f)),(f[:,0],f[:,1])),shape=(len(v),len(v)))+coo_matrix((np.ones(len(f)),(f[:,1],f[:,2])),shape=(len(v),len(v))),directed=False);return r,[np.where(l==c)[0] for c in range(l.max()+1) if (l==c).sum()>60]
def path(r,v,c,long):
    u=np.linalg.svd(r[c]-r[c].mean(0),full_matrices=False)[2][0];s=r[c]@u;k=24 if long else 6;b=np.linspace(s.min(),s.max(),k+1);p=np.array([v[c][(s>=b[q])&(s<=b[q+1])].mean(0) for q in range(k) if((s>=b[q])&(s<=b[q+1])).any()]);return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
R={}
for k,I in NM.items():
    R[k]={}
    CP=[(i,)+comps(i) for i in I];lg=k in('ptH','fcr','pl','fcu','fds','fdp','fpl','ecrl','ecrb','ed','edm','ecu','ei','epl','apl','epb')
    L=lambda e,ra,ab,th:np.array([path(r,(V:=bpv(i,e,ra,ab,th)[0]),c,lg) for i,r,cs in CP for c in cs])
    b=L(0,0,Z['ab'],thumbdirs(Z['ab'],Z['th']))
    for q,(e,ra,ab,th) in PO.items():x=L(e,ra,ab,thumbdirs(ab,th));R[k][q]=round(float((100*(x/b-1)).mean()),1)
    print(k,len(b),R[k],flush=True)
json.dump(R,open('/tmp/b/handmeas.json','w'))
