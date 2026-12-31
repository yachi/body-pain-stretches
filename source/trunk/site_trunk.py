"""Builds legs.html (phase 4)."""
import json,re,sys,html;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from trunk_data import *
from trunkmus import REC
S.update({'cuhn':('Cambridge University Hospitals：頸部運動','https://www.cuh.nhs.uk/patient-information/neck-exercises-and-advice'),
'frim':('Frimley Health NHS：頸同膊頭拉筋','https://www.fhft.nhs.uk/patients-and-visitors/patient-information-library/head-neck-and-shoulder-stretches'),
'chts':('Calderdale and Huddersfield NHS：軟組織拉筋','https://plr.cht.nhs.uk/download/1076/Soft%20tissue%20stretches%20A4'),
'ncmn':('North Cheshire and Mersey NHS：頸部活動','https://northcheshireandmersey.nhs.uk/media/emlfdohl/neck-range-of-motion-exercises-patient-advice-sheet.pdf'),
'dor':('University Hospitals Dorset：上肢拉筋','https://www.uhd.nhs.uk/uploads/about/docs/our_publications/patient_information_leaflets/Childrens_therapy/Childrens_physiotherapy/Upper_limb_stretching_sheet_2019_done.pdf'),
'suslb':('Sussex Community NHS：腰痛復康運動','https://www.sussexcommunity.nhs.uk/patients-and-visitors/resources/patient-resources/mechanical-low-back-pain/rehabilitation-exercises'),
'nhsf':('NHS：柔軟度運動','https://www.nhs.uk/live-well/exercise/flexibility-exercises/'),
'alb':('MyHealth Alberta：三頭肌拉筋','https://myhealth.alberta.ca/Health/aftercareinformation/pages/conditions.aspx?hwid=abr7628'),
'chtt':('Calderdale and Huddersfield NHS：膊頭毛巾拉筋','https://plr.cht.nhs.uk/download/1143/Anterior'),
'susf':('Sussex Community NHS：五十肩復康運動','https://www.sussexcommunity.nhs.uk/patients-and-visitors/resources/patient-resources/frozen-shoulder/rehabilitation-exercises'),
'wwl':('Wrightington, Wigan and Leigh NHS：腰背運動','https://www.wwl.nhs.uk/media/.leaflets/657835a18e50d7.90662950.pdf'),
'ncml':('North Cheshire and Mersey NHS：腰部活動','https://northcheshireandmersey.nhs.uk/media/4lnldy0f/lower-back-range-of-motion-exercises-patient-advice-sheet.pdf'),
'psup':('岡上肌遺體研究','https://doi.org/10.1016/j.jse.2018.06.003'),'pnek':('頸後肌肉拉長位置','https://doi.org/10.1016/j.jelekin.2021.102569'),'plat':('背闊肌拉長位置','https://doi.org/10.1016/j.jbiomech.2021.110324'),'pdia':('橫膈膜訓練同慢性腰痛','https://doi.org/10.1177/10538127261418331')})
from loctext import OFFT
R=json.load(open('/tmp/b/trunkmeas.json'))['R'];NM={s[0]:s[1] for s in ST};MN={m[0]:m[1] for g in G for m in g[1] if m[0]}
from trunkmus import STR4 as STR3
HID=dict(neckfwd='斜方肌同頭夾肌已隱藏',neckrot='斜方肌、夾肌同半棘肌已隱藏',levsc='斜方肌已隱藏',neckext='胸鎖乳突肌已隱藏',chin='表層肌肉已隱藏',twist='斜方肌已隱藏',cross='斜方肌已隱藏',sidebend='斜方肌已隱藏',bic='胸大肌同三角肌已隱藏',hbb='斜方肌同三角肌已隱藏',child='表層肌肉已隱藏')
link=lambda k:f'<a href="{S[k][1]}">{S[k][0]}</a>'
short=lambda t:t.split('（')[0]
def st(s):
    k,t,cap,steps,dose,no,src=s;w,h=SZ['t_'+k+'_s'];tall=w/h<.95;mus='、'.join(short(MN[q]) for q in STR3[k].split() if q in MN)
    mc=B(mus+('（'+HID[k]+'）' if HID.get(k) else ''));tgt='、'.join(f'<a href="#m{m[3]}">{short(m[1])}</a>' for g in G for m in g[1] if m[7]==k)
    return f'''<section id="s-{k}"><h2>{t}</h2><div class="ex"><div class="figs wide{" tallpair" if tall else ""}"><figure>{im("t_"+k+"_s",cap)}<figcaption>{cap}</figcaption></figure><figure class="an">{im("t_"+k+"_a",mus)}<figcaption>{mc}</figcaption></figure></div><ol>{"".join(f"<li>{x}</li>" for x in steps)}</ol><p class="dose">{dose}</p></div>
<p class="no"><strong>小心：</strong>{no}</p><p><strong>主要拉：</strong>{tgt}</p>{"<p class=src>出處："+"、".join(link(x) for x in src)+"</p>" if src else ""}<p class="top"><a href="#list">返去肌肉名單</a></p></section>'''
def mc(m):
    k,zh,en,no,o,i,a,s,note=m;fig=f'<div class="loc">{im("n_"+k,zh+"嘅位置")}</div>' if k else '<div class="loc none">圖待補</div>'
    r=R.get(k,{}).get(s) if k and s else None
    v=max(r) if r and '量度唔到' not in note and k!='sup' else None
    if k in OFFT:note+=OFFT[k]+'先睇到。'
    if k in DRAWN:note+='呢條肌肉係自己按課本描述畫，未經解剖老師核對。'
    q=''
    if s:q=f'<dt>拉法</dt><dd><a href="#s-{s}">{NM[s]}</a>'+(f'<span class="pc">模型拉長好明顯，但百分比偏大，只可以睇方向</span>' if v is not None and v>45 else f'<span class="pc">模型拉長約 {v:.0f}%</span>' if v is not None and v>=1.5 else '<span class="pc">方向啱，但模型量到嘅變化好細</span>' if v is not None else '')+'</dd>'
    return f'<article class="mu" id="m{no}">{fig}<h3>{zh}</h3><p class="en"><span lang="en">{en}</span> · TA2 {no}</p><dl><dt>起點</dt><dd>{o}</dd><dt>終點</dt><dd>{i}</dd><dt>作用</dt><dd>{a}</dd>{q}</dl>{f"<p class=note>{note}</p>" if note else ""}</article>'
CSS+='''.mus{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:16px;margin:14px 0 34px}.mu{background:var(--pan);border-radius:12px;padding:14px;scroll-margin-top:12px;min-width:0}.mu h3{margin:10px 0 0;font-size:1.1rem}.mu .en{margin:0 0 8px;font-size:.86rem;opacity:.75}.mu dl{display:grid;grid-template-columns:3em 1fr;gap:4px 10px;margin:0;font-size:.95rem}.mu dt{opacity:.7}.mu dd{margin:0}.mu .note{font-size:.86rem;margin:8px 0 0;opacity:.85}.pc{display:block;font-size:.86rem;opacity:.8}.loc{background:#fff;border-radius:8px;overflow:hidden;text-align:center;min-height:120px}.loc img{width:100%;height:auto;display:block}.loc.none{display:grid;place-items:center;color:#555;aspect-ratio:3/2}.jump{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.jump a{display:block;background:var(--pan);border-radius:10px;padding:12px 14px;text-decoration:none}'''
C=re.search(r'<footer>.*?</footer>',open('/tmp/site/index.html').read(),re.S)[0]
foot=f'''<footer><p>呢頁係一般資料，唔係診斷。人體同肌肉圖係電腦模型，唔係真人相。</p><p>肌肉名同編號跟 Terminologia Anatomica 第 2 版（TA2）。起點、終點同作用係一般解剖學知識，「模型拉長」係電腦模型同企直時比較，唔係真人量度，只可以用嚟睇方向。用咗嘅 PubMed 研究：{link("psup")}、{link("pnek")}、{link("plat")}、{link("pdia")}。</p>
<p>肌肉同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。人體外形：MakeHuman（CC0）。</p></footer>'''
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>軀幹、頸同上臂 79 條肌肉</title><meta name="description" content="頸、背、胸、肚、膊頭同上臂 79 條肌肉，逐條睇位置、作用同拉筋方法。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a></p><h1>軀幹、頸同上臂 79 條肌肉</h1><p>頸、背、胸、肚、膊頭同上臂，左右當一條計。每條都有起點、終點同作用，78 條有位置圖，拉得到嘅會連去 16 個拉筋動作。圖用右邊做例子。</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g[0]}（{len(g[1])}）</a></li>' for n,g in enumerate(G))}<li><a href="#st">16 個拉筋動作</a></li></ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況唔好自己拉，要求醫：</p><ul><li>胸口痛或者壓住，兼氣促、出冷汗，或者痛落手臂、下巴，要即刻叫救護車。</li><li>頸硬兼發燒、怕光或者嘔，要即刻求醫。</li><li>突然好劇烈嘅頸痛或者頭痛，兼睇嘢有重影、講嘢唔清、行路唔穩，要即刻求醫。</li><li>兩隻腳都麻或者冇力，下體附近麻，大小便有變，要即刻求醫。</li><li>跌親或者撞車之後頸痛，唔好拉，先求醫。</li></ul><p>有輕微拉感就夠，唔好彈，唔好痛過 3/10。</p></div>
{"".join(f'<h2 class="part" id="g{n}">{g[0]}</h2><div class="mus">{"".join(map(mc,g[1]))}</div>' for n,g in enumerate(G))}
<h2 class="part" id="st">16 個拉筋動作</h2>{"".join(map(st,ST))}</main>{foot}</body></html>'''
open('/tmp/gsite/trunk.html','w').write(H);print(len(H))
