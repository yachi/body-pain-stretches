from trunkmus import ids as _i
import re
LM={'pt':('pronator teres','uarm.R','radius.R','line'),'fcr':('flexor carpi radialis',),'pl':('palmaris longus',),'fcu':('flexor carpi ulnaris',),'fds':('flexor digitorum superficialis',),'fdp':('flexor digitorum profundus',),'fpl':('flexor pollicis longus',),'pq':('pronator quadratus','larm.R','radius.R','line'),
'br':('brachioradialis','uarm.R','radius.R','line'),'ecrl':('extensor carpi radialis longus',),'ecrb':('extensor carpi radialis brevis',),'ed':('extensor digitorum$',),'edm':('extensor digiti minimi',),'ecu':('extensor carpi ulnaris',),'sup_':('supinator','larm.R','radius.R','line'),'apl':('abductor pollicis longus',),'epb':('extensor pollicis brevis',),'epl':('extensor pollicis longus',),'ei':('extensor indicis',),
'apb':('abductor pollicis brevis',),'fpb':('flexor pollicis brevis',),'op':('opponens pollicis',),'adp':('adductor pollicis',),'adm':('abductor digiti minimi of right hand',),'fdm':('right flexor digiti minimi of hand',),'odm':('opponens digiti minimi of right hand',),'lum':('lumbrical muscles of hand',),'di':('dorsal interossei muscles of hand',),'pi':('palmar interossei',)}
def ids(PN,mus,rx):return [i for i in _i(PN,mus,rx) if not re.search('ligament|foot|toe|plantar',PN[i]['name'].lower())]
STR5=dict(sup='pt pq',pron='sup_')
