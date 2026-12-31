"""Phase 6: which model parts are each muscle, and how to look at them. key:(regex, [(view, cut, hide, ghost, extra)...], pad)"""
L='Levator'
SK='S' # skull
EYE=('Sclera.r',)
EAR=('EAR',)
def v(d,cut=None,hide='',ghost='',extra=(),pad=None):return dict(d=d,cut=cut,hide=hide,ghost=ghost,extra=extra,pad=pad)
f=v('f');fl=v('fl');l=v('l');bl=v('bl')
et=v('t','top',extra=EYE);el=v('l','near',extra=EYE,hide='zygomatic');ef=v('f',extra=EYE)
MC='vertebra|atlas|axis' 
mc=lambda *e:v('m','mid',extra=e)
pb=v('b','near',hide=MC+'|manubrium|clavicle|rib')
pl=v('l',ghost='mandible|thyroid cart',hide=MC+'|manubrium|clavicle|rib')
lb=v('b',None,hide=MC+'|manubrium|clavicle|rib|skull',extra=('Epiglottis',));ll=v('l',None,hide=MC+'|manubrium|clavicle|rib|skull',ghost='thyroid cart',extra=('Epiglottis',))
ei=v('l',extra=EAR);eb=v('eb',extra=EAR,hide='SKALL')
LM={
'sr':('^Superior rectus muscle',[et,el]),'ir':('^Inferior rectus muscle',[ef,el]),'mr':('^Medial rectus muscle',[et,ef]),'lr':('^Lateral rectus muscle',[et,el]),
'so':('^Superior oblique muscle',[et,ef]),'io':('^Inferior oblique muscle',[ef,el]),'lps':('^Levator palpebrae',[et,el]),
'fro':('^Frontalis',[f,fl]),'occ':('^Occipitalis',[v('b'),bl]),'tpa':('^Temporoparietalis',[l,fl]),'proc':('^Procerus',[f,fl]),'nas':('^Nasalis|part of nasalis',[f,fl]),'dsn':('^Depressor septi',[f,v('fu')]),
'ooc':('part of orbicularis oculi',[f,fl]),'cor':('^Corrugator',[f,fl]),'dsu':('^Depressor supercilii',[f,fl]),'oor':('^Orbicularis oris',[f,fl]),'dao':('^Depressor anguli',[f,fl]),'tme':('^Transversus menti',[f,v('fu')]),
'ris':('^Risorius',[f,fl]),'zma':('^Zygomaticus major',[f,fl]),'zmi':('^Zygomaticus minor',[f,fl]),'lls':('^Levator labii superioris\\.',[f,fl]),'lln':('^Levator nasolabialis',[f,fl]),'dli':('^Depressor labii',[f,fl]),'lao':('^Levator anguli',[f,fl]),'buc':('^Bucinator',[fl,l]),'men':('^Mentalis',[f,fl]),'plat':('^Platysma',[f,fl]),
'aua':('^Auricularis anterior',[ei,v('fl',extra=EAR)]),'aus':('^Auricularis superior',[ei,v('bl',extra=EAR)]),'aup':('^Auricularis posterior',[ei,v('bl',extra=EAR)]),
**{k:(p,[v('l',extra=EAR,pad=.022),v('ef',extra=EAR,pad=.022,hide='SKALL')]) for k,p in dict(hma='^Helicis major',hmi='^Helicis minor',tra='^Tragicus',ant='^Antitragicus',pyr='^Pyramidal muscle of a').items()},
**{k:(p,[eb,v('em',extra=EAR,hide='SKALL')]) for k,p in dict(tva='^Transverse muscle of auricle',oba='^Oblique muscle of auricle').items()},
**{k:(p,[v('l','near',extra=EAR,pad=.03),v('ft',hide='SKALL',extra=('Tympanic membrane.r',),pad=.006)]) for k,p in dict(tty='^Tensor tympani',sta='^Stapedius').items()},
'mas':('part of masseter',[l,fl]),'tem':('^Temporalis',[l,fl]),'lpt':('head of lateral pterygoid',[v('l',ghost='mandible|zygomatic'),v('u',ghost='mandible',hide=MC)]),'mpt':('^Medial pterygoid|head of medial',[v('m','mid'),v('b',hide=MC,cut='near')]),
'ggl':('^Genioglossus',[mc('Tongue'),v('fu',ghost='mandible',hide=MC,extra=('Tongue',))]),'hgl':('^Hyoglossus',[v('l',ghost='mandible|zygomatic',hide=MC,extra=('Tongue',)),mc()]),'sgl':('^Styloglossus',[v('l',ghost='mandible|zygomatic',hide=MC,extra=('Tongue',)),v('bl',ghost='mandible',hide=MC,extra=('Tongue',))]),
**{k:(p,[mc('Tongue'),v('ft',cut='top2',ghost='mandible',hide=MC+'|maxilla|sphen|occip|front|parie|temp|nas|ethm|palat|vomer|concha|zygo|lacr|sinus|upper',extra=('Tongue',))]) for k,p in dict(slo='^Superior longitudinal muscle',ilo='^Inferior longitudinal muscle',tvl='^Transverse muscle of tongue',vel='^Vertical muscle of tongue').items()},
'lvp':('^Levator veli',[mc('Soft palate'),pb]),'tvp':('^Tensor veli',[mc('Soft palate'),pb]),'uvu':('^Uvular',[mc('Soft palate'),pb]),'pgl':('^Palatoglossus',[mc('Tongue','Soft palate'),pb]),'pph':('^Palatopharyngeus',[mc('Soft palate'),pb]),
'spc':('^Superior pharyngeal con',[pb,pl]),'mpc':('^Middle pharyngeal con',[pb,pl]),'ipc':('^Inferior pharyngeal con',[pb,pl]),'sph':('^Stylopharyngeus',[pb,pl]),'spp':('^Salpingopharyngeus',[pb,mc()]),
'cth':('part of cricothyroid',[v('f',hide=MC+'|skull|clav|manu|rib'),v('l',hide=MC+'|skull|clav|manu|rib')]),'pca':('^Posterior crico-ary',[lb,ll]),'lca':('^Lateral crico-ary',[ll,lb]),'tar':('part of thyro-arytenoid',[ll,lb]),'voc':('^Vocalis',[ll,v('t',hide=MC+'|skull|clav|manu|rib|hyoid',ghost='thyroid cart')]),'oar':('^Oblique arytenoid|part of oblique arytenoid',[lb,ll]),'tra2':('^Transverse arytenoid',[lb,ll]),
**{k:(p,[v('pt'),v('pm','mid')]) for k,p in dict(ilc='^Iliococcygeus',pcg='^Pubococcygeus',pua='^Pubo-analis').items()},
'coc':('^Coccygeus',[v('pu'),v('pm','mid')]),
'dtp':('^Deep transverse perineal',[v('pu'),v('pf')]),'eus':('^External urethral',[v('pf'),v('pm','mid')]),'eas':('^External anal',[v('pu'),v('pm','mid')]),
}
PEL=set('ilc pcg pua coc dtp eus eas'.split());UNP={'tme','uvu','oar','tra2','eus'}
EARS=set('aua aus aup hma hmi tra ant pyr tva oba tty sta'.split())
