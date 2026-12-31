"""Builds fascia.html (phase 8). First packs pictures (skip with nopack)."""
import re,sys,os;sys.path.insert(0,'/tmp/b')
exec(open('/tmp/b/img_body.py').read().split('for f in')[0])
import fascia_data as FD
if 'nopack' not in sys.argv:
    for g,L_ in FD.G+[('',FD.L)]:
        for t in L_:
            a=[op(f'loc_f{t[0]}_{j}') for j in(0,1)];w,h=a[0].size;Wm=Image.new('RGBA',(w*2,h),'white')
            for j in(0,1):Wm.alpha_composite(a[j],(j*w,0))
            sv(Wm.convert('RGB'),'f_'+t[0],600)
exec(open('/tmp/b/site_body.py').read().split("L=[\n")[0])
from fascia_data import *
CSS+=re.search(r"CSS\+='''(.*?)'''",open('/tmp/b/site_fore.py').read(),re.S)[1]
CSS+='''.vd{display:inline-block;margin:0 0 8px;padding:4px 10px;border-radius:999px;font-size:.88rem;font-weight:600;border:1.5px solid currentColor}.vd.no,.vd.bad{color:#a61b1b}.vd.load,.vd.mix{color:#0b5a9c}.vd.rest,.vd.mid{color:#7a4a00}.vd.ok{color:#1c6b34}.vd.un{color:#555}.mu ul{margin:0;padding-left:1.1em}.mu h4{margin:10px 0 2px;font-size:.92rem;opacity:.75;font-weight:600}.mu p{margin:4px 0}@media(prefers-color-scheme:dark){.vd.no,.vd.bad{color:#ff9d92}.vd.load,.vd.mix{color:#8cc4ff}.vd.rest,.vd.mid{color:#f2c27a}.vd.ok{color:#8fdca6}.vd.un{color:#bbb}}'''
lk=lambda s:'、'.join(f'<a href="{SR[k][1]}">{SR[k][0]}</a>' for k in s)
li=lambda do:''.join('<li>'+(f'<a href="{h}">{x}</a>' if h else x)+'</li>' for x,h in do)
def card(t):
    k,zh,en,mu,(c,v),why,do,av,src=t
    return f'''<article class="mu" id="f-{k}"><div class="loc">{im("f_"+k,zh+"嘅位置")}</div><h3>{zh}</h3><p class="en"><span lang="en">{en}</span></p><p class="vd {c}">{v}</p><dl><dt>包住</dt><dd>{mu}</dd></dl><p>{why}</p><h4>可以做</h4><ul>{li(do)}</ul><h4>小心</h4><p>{av}</p>{f"<p class=src>出處：{lk(src)}</p>" if src else ""}</article>'''
def line(t):
    k,zh,en,mu,(c,v),why,do=t
    return f'''<article class="mu" id="l-{k}"><div class="loc">{im("f_"+k,zh+"經過嘅肌肉")}</div><h3>{zh}</h3><p class="en"><span lang="en">{en}</span></p><p class="vd {c}">{v}</p><dl><dt>經過</dt><dd>{mu}</dd></dl><p>{why}</p><h4>逐段拉</h4><ul>{li(do)}</ul></article>'''
nf=sum(len(l) for _,l in G)
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{nf} 塊筋膜同 {len(L)} 條筋膜線</title><meta name="description" content="逐塊筋膜睇位置、包住乜、拉唔拉得到，同埋筋膜線有幾多解剖證據。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><p><a href="index.html">返去全身</a></p><h1>{nf} 塊筋膜同 {len(L)} 條筋膜線</h1><p>筋膜係包住肌肉嘅薄膜。大部分冇得單獨拉，拉入面嘅肌肉，佢就會一齊緊。圖入面藍色係筋膜，紅色係佢包住嘅肌肉。</p></header><main>
<ul class="jump" id="list">{"".join(f'<li><a href="#g{n}">{g}（{len(l)}）</a></li>' for n,(g,l) in enumerate(G))}<li><a href="#lines">筋膜線（{len(L)}）</a></li></ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況要即刻去急症：</p><ul><li>手或者腳突然劇痛、繃緊、麻痺，尤其跌傷、骨折或者打石膏之後。</li><li>一塊皮膚又紅又熱，痛得好犀利而且擴散得快，兼發燒。</li></ul></div>
<h2 class="part">筋膜拉唔拉得長？</h2><ul><li><strong>拉完會軟少少。</strong>40 人試驗：靜止拉小腿 5 分鐘，筋膜同肌肉都即刻軟咗。試驗只量即時效果，唔知維持幾耐。<a href="{SR["war"][1]}">{SR["war"][0]}</a></li><li><strong>真係變長就難好多。</strong>一個力學模型計到，用手推壓大髀筋膜同足底筋膜，就算只變形 1%，都要超出正常生理範圍嘅力。<a href="{SR["chau"][1]}">{SR["chau"][0]}</a></li><li><strong>泡沫滾筒有少少用。</strong>做多過 4 星期，大髀柔軟度有改善，小腿就冇。參加者全部係健康人，唔係痛症病人。<a href="{SR["foam"][1]}">{SR["foam"][0]}</a></li></ul>
{"".join(f'<h2 class="part" id="g{n}">{g}</h2><div class="mus">{"".join(map(card,l))}</div>' for n,(g,l) in enumerate(G))}
<h2 class="part" id="lines">{len(L)} 條筋膜線</h2><p>筋膜線係一種講法：幾塊肌肉經筋膜串埋一條長線。「證據強」只係話解剖時見到兩塊肌肉連住，唔等於拉一頭可以醫另一頭。</p><p>8 個試驗、354 人試過拉或者按淺背線其中一段，再量遠處嘅柔軟度。效果細，亦可能係零。<a href="{SR["burk"][1]}">{SR["burk"][0]}</a></p><p>頭 6 條嘅證據出自 {lk(["wilke1"])}，手臂 3 條出自 {lk(["wilke2"])}。圖入面藍色係成條線經過嘅肌肉。</p>
<div class="mus">{"".join(map(line,L))}</div></main>
<footer><p>呢頁係一般資料，唔係診斷。寫住「搵唔到單獨拉佢嘅研究」嘅，連去嘅係拉入面嗰塊肌肉嘅動作。圖係電腦模型，唔係真人相。</p>
<p>肌肉、筋膜同骨骼圖：改自 <a href="https://www.z-anatomy.com/">Z-Anatomy</a> 同 BodyParts3D（© The Database Center for Life Science，CC BY 4.0）。部分細肌肉同髕腱係自己畫，未經解剖老師審核。本頁嘅圖以 <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.zh_TW">CC BY-SA 4.0</a> 發佈，轉用要註明出處同用返同一個授權。</p></footer></body></html>'''
open('/tmp/gsite/fascia.html','w').write(H);print(len(H),nf)
