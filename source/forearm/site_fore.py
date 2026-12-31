"""Builds legs.html (phase 5)."""
import json,re,sys,html;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from fore_data import *

HS={};exec('S0='+re.search(r"S=(\{.*?\n'lpt'.*?\})",hand,re.S)[1],HS);S.update({k:v for k,v in HS['S0'].items() if k not in S})
S.update({'cuhw':('Cambridge University Hospitals：手腕被動運動','https://www.cuh.nhs.uk/patient-information/hand-therapy-passive-wrist-exercises'),
'cuhf':('Cambridge University Hospitals：手指運動','https://www.cuh.nhs.uk/patient-information/hand-therapy-active-finger-exercises'),
'leeds':('Leeds Teaching Hospitals NHS：手踭運動','https://leedsth.nhs.uk/patients/resources/elbow-exercises'),
'leic':('Leicester Hospitals NHS：手指、手同手腕運動','https://yourhealth.leicestershospitals.nhs.uk/library/csi/therapies/physiotherapy/1202-finger-hand-and-wrist-exercises-for-sprains-and-injury/file'),
'pecr':('PubMed：伸腕肌拉長位置遺體研究（2007）','https://doi.org/10.1016/j.jse.2007.03.022'),
'pecb':('PubMed：屈腕加屈手指遺體研究（2017）','https://doi.org/10.1016/j.clinbiomech.2017.08.008'),
'psh':('PubMed：伸腕肌超聲波彈性研究（2018）','https://doi.org/10.4055/cios.2018.10.1.47')})
R=json.load(open('/tmp/b/handmeas.json'));FO=json.load(open('/tmp/b/foremeas.json'))
for k in('pt','pq'):R[k]={'sup':sum(FO[k]['sup-pron'])/len(FO[k]['sup-pron'])}
NM={s[0]:s[1] for s in ST}
link=lambda k:f'<a href="{S[k][1]}">{S[k][0]}</a>'
short=lambda t:t.split('（')[0]
def st(s):
    k,t,(si,sc),(ai,ac),steps,dose,no,src=s;w,h=SZ[si];tall=w/h<.95
    tgt='、'.join(f'<a href="#m{m[3]}">{short(m[1])}</a>' for g in G for m in g[1] if m[7]==k)
    return f'''<section id="s-{k}"><h2>{t}</h2><div class="ex"><div class="figs wide{" tallpair" if tall else ""}"><figure>{im(si,sc)}<figcaption>{sc}</figcaption></figure><figure class="an">{im(ai,ac)}<figcaption>{B(ac)}</figcaption></figure></div><ol>{"".join(f"<li>{x}</li>" for x in steps)}</ol><p class="dose">{dose}</p></div>
<p class="no"><strong>小心：</strong>{no}</p><p><strong>主要拉：</strong>{tgt}</p><p class=src>出處：{"、".join(link(x) for x in src)}</p><p class="top"><a href="#list">返去肌肉名單</a></p></section>'''
def mc(m):
    k,zh,en,no,o,i,a,s,note=m;fig=f'<div class="loc">{im("h_"+k,zh+"嘅位置")}</div>' if k else '<div class="loc none">圖待補</div>'
    v=R.get(k,{}).get(s) if k and s and k not in('sup_','pi') else None
    q=''
    if s:q=f'<dt>拉法</dt><dd><a href="#s-{s}">{NM[s]}</a>'+(f'<span class="pc">模型拉長好明顯，但百分比偏大，只可以睇方向</span>' if v is not None and v>45 else f'<span class="pc">模型拉長約 {v:.0f}%</span>' if v is not None and v>=1.5 else '<span class="pc">方向啱，但模型量到嘅變化好細</span>' if v is not None else '')+'</dd>'
    return f'<article class="mu" id="m{no}">{fig}<h3>{zh}</h3><p class="en"><span lang="en">{en}</span> · TA2 {no}</p><dl><dt>起點</dt><dd>{o}</dd><dt>終點</dt><dd>{i}</dd><dt>作用</dt><dd>{a}</dd>{q}</dl>{f"<p class=note>{note}</p>" if note else ""}</article>'
CSS+='''.mus{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:16px;margin:14px 0 34px}.mu{background:var(--pan);border-radius:12px;padding:14px;scroll-margin-top:12px;min-width:0}.mu h3{margin:10px 0 0;font-size:1.1rem}.mu .en{margin:0 0 8px;font-size:.86rem;opacity:.75}.mu dl{display:grid;grid-template-columns:3em 1fr;gap:4px 10px;margin:0;font-size:.95rem}.mu dt{opacity:.7}.mu dd{margin:0}.mu .note{font-size:.86rem;margin:8px 0 0;opacity:.85}.pc{display:block;font-size:.86rem;opacity:.8}.loc{background:#fff;border-radius:8px;overflow:hidden;text-align:center;min-height:120px}.loc img{width:100%;height:auto;display:block}.loc.none{display:grid;place-items:center;color:#555;aspect-ratio:3/2}.jump{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.jump a{display:block;background:var(--pan);border-radius:10px;padding:12px 14px;text-decoration:none}'''
C=re.search(r'<footer>.*?</footer>',open('/tmp/site/index.html').read(),re.S)[0]
foot=f'''<footer><p>呢頁係一般資料，唔係診斷。人體同肌肉圖係電腦模型，唔係真人相。</p><p>肌肉名同編號跟 Terminologia Anatomica 第 2 版（TA2）。起點、終點同作用係一般解剖學知識，「模型拉長」係電腦模型同放鬆伸直嘅手比較，唔係真人量度，只可以用嚟睇方向。手嘅動作用 BodyParts3D 模型量度。</p>
<p>肌肉同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。人體外形：MakeHuman（CC0）。</p></footer>'''
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>前臂同手 30 條肌肉</title><meta name="description" content="前臂同手 30 條肌肉，逐條睇位置、作用同拉筋方法。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a> · <a href="hand.html">手部痛位</a></p><h1>前臂同手 30 條肌肉</h1><p>由手踭到手指，左右當一條計。每條都有起點、終點同作用，29 條有位置圖，拉得到嘅會連去 9 個動作。圖用右手做例子。</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g[0]}（{len(g[1])}）</a></li>' for n,g in enumerate(G))}<li><a href="#st">9 個動作</a></li></ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況唔好自己拉，要求醫：</p><ul><li>跌親或者撞親之後痛、變形，或者郁唔到，要即刻求醫。</li><li>關節又紅又熱又腫，兼發燒，要即刻求醫。</li><li>隻手突然冇力或者冇感覺，要即刻求醫。</li><li>一直麻痺，或者拇指根啲肌肉變薄，要盡快見醫生。</li></ul><p>有輕微拉感就夠，唔好彈，唔好痛過 3/10。</p></div>
{"".join(f'<h2 class="part" id="g{n}">{g[0]}</h2><div class="mus">{"".join(map(mc,g[1]))}</div>' for n,g in enumerate(G))}
<h2 class="part" id="st">9 個動作</h2>{"".join(map(st,ST))}</main>{foot}</body></html>'''
open('/tmp/gsite/forearm.html','w').write(H);print(len(H))
