from pan import *
import os
which=sys.argv[1];res=tuple(map(int,sys.argv[2].split('x')));sm=int(sys.argv[3])
CAM={'1':((5,-8,2.2),(-.55,0,.45),4.6),'2':((1.2,6.5,5.5),(-.35,0,.05),4.6),'3':((3.2,-8,3),(-.45,0,.05),4.6)}
RP={'1':dict(ext=62,rad=0,straight=1,curl={'all':(-6,-4,-2)},thumb=(5,5,0,0)),
 '2a':dict(ext=28,rad=12,curl={'all':(22,28,15)},thumb=(20,0,15,15)),'2b':dict(ext=-28,rad=-14,curl={'all':(22,28,15)},thumb=(20,0,15,15)),
 '3':dict(ext=0,rad=0,curl={'all':(14,18,10)},spread={'2':-6,'4':5,'5':10},thumb=(5,0,5,5))}
k=which[0];c=CAM[k];key='1' if k=='1' else which[:2] if k=='2' else '3'
mode=which[-1] # s skin, m muscles
T=Tm(np.eye(3) if k=='1' else NEUT);reset()
P,fc,rest,fl,J,_=arm('R',RP[key]);PW=(T[:3,:3]@P.T).T
info={'fl':fl,'J':{a:(T[:3,:3]@b).tolist() for a,b in J.items()}}
if mode=='s':
    mesh('R',P,fc,T,skin(),hlmask(rest,fl,'palm') if k=='1' else None)
    np.save(f'/tmp/r/{which}_R.npy',PW)
    if k in '13':
        if k=='1':
            PL,fL,rL,_,JL,_=arm('L',dict(ext=-8,rad=0,straight=1,curl={'all':(12,18,10)},thumb=(10,10,5,5)));R=place(JL,'L',(0,-1,.3),(1,.0,.1));tgt=np.mean([info['J']['finger3-2.R'],info['J']['finger4-2.R']],0);ap=(-1,0,-.2)
            hc=R@np.mean([JL['finger3-1.L'],JL['finger3-2.L']],0)
        else:
            PL,fL,rL,_,JL,_=arm('L',dict(ext=-10,rad=0,straight=1,curl={'all':(72,16,8)},spread={'2':-3,'5':5},thumb=(-25,25,0,0)));R=place(JL,'L',(0,-1,0),(0,0,-1))
            z0=PW[sorted({a for f in fc for a,_ in f})];z0=z0[(z0[:,0]>.3)&(z0[:,0]<.75)][:,2].min();hc=R@JL['finger3-1.L'];tgt=np.array([float(os.environ.get('XX','.6')),-.3,z0-.13]);ap=(0,1,0)
        PLw=(R@PL.T).T+(tgt-hc);sel=fL if k=='1' else [f for f in fL if all(PLw[a,2]>z0+.03 and rL[a,0]>1.0 for a,_ in f)]
        off=contact(PLw,sel,PW,fc,ap);PLw+=off
        if k=='3':
            o2=contact(PLw,[f for f in fL if all(.1<rL[a,0]<1.0 for a,_ in f)],PW,fc,(0,0,1));PLw+=o2;off=off+o2
            o3=contact(PLw,[f for f in fL if all(rL[a,0]>1.3 for a,_ in f)],PW,fc,(0,1,0),.01);o3=np.clip(o3,-.3,.3);PLw+=o3;off=off+o3
        print('OFF',off)
        mesh('L',PLw,fL,Tm(),skin());np.save(f'/tmp/r/{which}_L.npy',PLw);info['JL']={a:(R@b+tgt-hc+off).tolist() for a,b in JL.items()}
        json.dump([[a for a,_ in f] for f in fL],open('/tmp/r/fL.json','w'))
    json.dump([[a for a,_ in f] for f in fc],open('/tmp/r/fR.json','w'))
else:
    e=RP[key];anatomy(T,e['ext'],e['rad'],{i:'flx' for i in FLX} if k=='1' else {**{i:'ecr' for i in ECR},**{i:'flx' for i in FCU}} if k=='2' else {i:'ecu' for i in ECU})
info['cam']=[c[0],c[1],c[2],res];json.dump(info,open(f'/tmp/r/{which}.json','w'))
tg=np.array(c[1]);cam=tg+n(np.array(c[0])-tg)*12
shoot(cam,tg,c[2],res,f'/tmp/r/{which}.png',sm)
