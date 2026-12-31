import sys;sys.path.insert(0,'/tmp/w')
from hand import *
O=json.load(open('/tmp/w/opp.json'));Z4=(5,5,3)
G={'straight':(0,0,0),'hook':(0,90,60),'fist':(80,95,60),'table':(85,0,0),'sfist':(85,95,0)}
side=n(np.array([.9,-.5,.2]));frt=n(np.array([.35,-.9,.2]))
FD={i:'flx' for i in('FJ1475','FJ1499','FJ1497')}
EXT={i:'flx' for i in('FJ1489','FJ1490','FJ1492','FJ1491','FJ1472','FJ1517','FJ1493')}
DQ={i:'ecu' for i in('FJ1484','FJ1494')};ADD={i:'flx' for i in('FJ1481','FJ1515')};THN={i:'ecu' for i in('FJ1483','FJ1501')}
LUM={i:'flx' for i in('FJ1510','FJ1511','FJ1475','FJ1499','FJ1497','FJ1502')}
P_={}
for k,a in G.items():P_['g_'+k]=dict(ab={'all':a},th=(15,5,0,0) if 'fist' not in k else (10,15,0,0),cam=side,hl=FD)
P_['opp2']=dict(ab=O['opp2'][0],th=O['opp2'][1],cam=side,hl=DQ);P_['opp5']=dict(ab=O['opp5'][0],th=O['opp5'][1],cam=frt,hl=DQ)
P_['C']=dict(ab={'all':(30,35,20)},th=(35,15,10,15),cam=side,hl=THN)
P_['L']=dict(ab={'all':Z4},th=(12,24,-5,-5),cam=frt,hl=ADD)
P_['open']=dict(ab={'all':(-5,0,0)},th=(8,24,-5,-5),spread={'2':8,'4':-6,'5':-14},cam=frt,hl=LUM)
P_['mapP']=dict(ab={'all':Z4},th=(8,12,0,0),spread={'2':3,'4':-3,'5':-6},cam=np.array([0,-1.,0.0001]),hl=None)
P_['mapD']=dict(ab={'all':Z4},th=(8,12,0,0),spread={'2':3,'4':-3,'5':-6},cam=np.array([0,1.,0.0001]),hl=None)
P_['hk']=dict(ab={'all':G['hook']},th=(15,5,0,0),cam=side,hl={'FJ1510':'flx','FJ1509':'flx'});P_['opp5b']=dict(P_['opp5'],cam=n(np.array([.95,.25,.2])),hl={'FJ1495':'flx','FJ1494':'flx','FJ1484':'flx'})
XF={'ext':(-60,{'all':(18,18,10)},(5,-5,5,5)),'efist':(-50,{'all':(75,85,45)},(10,0,20,20))}
FEXT={i:'flx' for i in('FJ1492','FJ1491','FJ1493')}
def run(k,mode,res,sm):
    out=f'/tmp/r2/{k}_{mode}.png';reset()
    if k in XF:
        E_,AB,TH=XF[k]
        T=Tm();tg=np.array([-.55,0,-.35]);cam=tg+n(np.array([5.5,-8,2.6]))*12;sc=4.6
        ps=skinpose(ext=E_,ab=AB,thumb=TH,straight=1)
        if mode=='m':anat(T,E_,0,AB,thumbdirs(AB,TH),EXT if k=='ext' else FEXT)
        else:
            P,fc,rest,fl,J,_=arm('R',ps);t=rest[:,0]/fl;hl=.55*smooth(t,-1,-.75)*(1-smooth(t,-.35,-.1))*smooth(rest[:,2],-.05,.2)
            mesh('R',P,fc,T,skin(),hl)
            a=math.radians(-E_);F=np.array([math.cos(a),0,-math.sin(a)]);D=np.array([math.sin(a),0,math.cos(a)])
            PL,fL,rL,_,JL,_=arm('L',dict(ext=-6,rad=0,straight=1,curl={'all':(12,14,8)},thumb=(5,15,0,0)));R=place(JL,'L',(0,-1,.0),D)
            hc=R@np.mean([JL['finger3-1.L'],JL['finger3-2.L']],0);tgt=F*(.85 if k=='ext' else .55)
            PLw=(R@PL.T).T+(tgt-hc);off=contact(PLw,fL,P,fc,-D);PLw+=off;print('OFF',off)
            mesh('L',PLw,fL,Tm(),skin());np.savez(f'/tmp/r2/{k}.npz',R=P,L=PLw,fR=[[a for a,_ in f] for f in fc],fL=[[a for a,_ in f] for f in fL])
        shoot(cam,tg,sc,res,out,sm);return
    p=P_[k];T=Tm(UP);tg=np.array([.0,0,.72]) ;cam=tg+p['cam']*12;sc=2.75
    if k[:3]=='map':tg=np.array([0,0,.55]);cam=tg+p['cam']*12;sc=3.1
    if mode=='s':
        P,fc,rest,fl,J,_=arm('R',skinpose(ab=p['ab'],thumb=p['th'],spread=p.get('spread')));mesh('R',P,fc,T,skin())
        np.savez(f'/tmp/r2/{k}.npz',P=P);json.dump(dict(J={a:b.tolist() for a,b in J.items()},cam=cam.tolist(),tg=tg.tolist(),sc=sc,res=res),open(f'/tmp/r2/{k}.json','w'))
    else:anat(T,0,0,p['ab'],thumbdirs(p['ab'],p['th']),p['hl'])
    shoot(cam,tg,sc,res,out,sm)
if __name__=='__main__':
    res=tuple(map(int,sys.argv[1].split('x')));sm=int(sys.argv[2])
    for a in sys.argv[3:]:
        k,m=a.rsplit(':',1);w=(res[0]*1.35//2*2,res[0]) if k in XF else res
        run(k,m,tuple(int(x) for x in w),sm)
