import json,gzip,numpy as np
B='/tmp/pk/n_dagnoanatomy-model/package/model/'
A=json.load(open(B+'atlas.json'));C={}
def part(p):
    c=p['chunk']
    if c not in C:C[c]=gzip.open(B+A['chunks'][c]['gzip']).read()
    v=np.frombuffer(C[c],'<f4',p['vertexCount']*3,p['positions']).reshape(-1,3).astype(float)
    span=p['indexCount'];
    i=np.frombuffer(C[c],'<u4',span,p['indices']).reshape(-1,3)
    return v,i
