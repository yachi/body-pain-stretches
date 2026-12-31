import sys;sys.path.insert(0,'/tmp/w')
from hand import *
from scipy.optimize import minimize
import time
t0=time.time();P,fc,*_=arm('R',skinpose());print('arm s',time.time()-t0)
res={}
def solve(f,x0):
    def pose(x):
        a=x[4:7];ab={g:((5,8,5) if f!='2' else (15,20,12)) for g in FI};ab[f]=tuple(a)
        if f=='5':ab['4']=tuple(.7*a);ab['3']=tuple(.35*a);ab['2']=tuple(.15*a)
        if f=='4':ab['5']=tuple(.8*a);ab['3']=tuple(.6*a);ab['2']=tuple(.2*a)
        return ab,tuple(x[:4])
    def cost(x):
        ab,th=pose(x);P=arm('R',skinpose(ab=ab,thumb=th))[0]
        A=P[PAD['1']];B=P[PAD[f]];d=np.linalg.norm(A[:,None]-B[None],axis=2)
        gap=np.sort(d.ravel())[:20].mean()
        lo=np.array([0,-40,-5,-5,0,0,0]);hi=np.array([75,45,60,60,75,75,45])
        return (gap-.03)**2*400+(np.linalg.norm(A.mean(0)-B.mean(0))-.17)**2*60+1e-5*np.sum((x-x0)**2)*.3+.02*np.sum(np.clip(lo-x,0,None)**2+np.clip(x-hi,0,None)**2)
    r=minimize(cost,x0,method='Powell',options=dict(maxiter=6,xtol=.5,ftol=1e-4));print(f,np.round(r.x,1),r.fun)
    return pose(r.x)
res['opp5']=solve('5',np.array([55.,-15,25,25,55,45,25]))
res['opp2']=solve('2',np.array([45.,10,15,25,45,45,25]))
json.dump(res,open('/tmp/w/opp.json','w'))
T=Tm(UP);tg=np.array([0,0,.75]);cam=tg+n(np.array([.35,-.9,.2]))*12;cam2=tg+n(np.array([.9,-.5,.2]))*12
res['C']=({'all':(30,35,20)},(35,15,10,15));res['L']=({'all':(5,5,3)},(10,40,-5,-5))
for k,(ab,th) in res.items():
  for m,c in(('a',cam),('b',cam2)):
    reset();P,fc,*_=arm('R',skinpose(ab=ab,thumb=th));mesh('R',P,fc,T,skin());shoot(c,tg,2.6,(500,600),f'/tmp/r2/{k}_{m}.png',12)
