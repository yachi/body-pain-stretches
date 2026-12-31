import json
PIN=json.load(open('/tmp/w/pin.json'))
S={ # sources
'ruh':('RUH Bath NHS：De Quervain’s','https://ruh.nhs.uk/patients/patient_information/HTH008_De_Quervains.pdf'),
'bdq':('Berkshire NHS：De Quervain’s','https://www.berkshirehealthcare.nhs.uk/advice/de-quervain-s-tendinopathy'),
'nma':('PubMed：De Quervain 30 項研究綜合分析（2023）','https://doi.org/10.1001/jamanetworkopen.2023.37001'),
'tfcc':('PubMed：TFCC 復康計劃','https://doi.org/10.1177/17589983211033313'),
'ecu':('PubMed：ECU 肌腱炎回顧','https://doi.org/10.1177/15589447221127331'),
'inform':('NHS inform：手同手腕運動','https://www.nhsinform.scot/illnesses-and-conditions/muscle-bone-and-joints/arm-shoulder-and-hand-problems-and-conditions/exercises-for-wrist-hand-and-finger-problems'),
'cts':('Berkshire NHS：腕管綜合症','https://www.berkshirehealthcare.nhs.uk/advice/carpal-tunnel-syndrome'),
'ctsc':('PubMed：Cochrane 腕管運動回顧（2012）','https://doi.org/10.1002/14651858.CD009899'),
'king':('Kingston NHS：拇指根關節炎','https://www.kingstonandrichmond.nhs.uk/patients-and-families/patient-leaflets/thumb-base-osteoarthritis'),
'torb':('Torbay NHS：拇指關節炎','https://www.torbayandsouthdevon.nhs.uk/uploads/25908.pdf'),
'devon':('Royal Devon NHS：拇指根運動','https://www.royaldevon.nhs.uk/media/kpnfu2mc/exercises-for-base-of-thumb-arthritis-rd-25-847-001.pdf'),
'dup':('NHS：Dupuytren’s contracture','https://www.nhs.uk/conditions/dupuytrens-contracture/'),
'oa':('PubMed：Cochrane 手部關節炎運動回顧（2017）','https://doi.org/10.1002/14651858.CD010388.pub2'),
'trig':('North Tees NHS：扳機指','https://www.nth.nhs.uk/resources/hand-therapy-trigger-finger/'),
'golf':('Leicestershire NHS：Golfer’s elbow','https://www.leicspart.nhs.uk/wp-content/uploads/2026/06/LPT-CHSMSK15-Golfers-Elbow.pdf'),
'ten':('Leicestershire NHS：Tennis elbow','https://www.leicspart.nhs.uk/wp-content/uploads/2026/06/LPT-CHSMSK17-Tennis-Elbow.pdf'),
'optima':('PubMed：手肘至手部運動回顧（2015）','https://doi.org/10.1016/j.jmpt.2015.06.002'),
'cub':('North Tees NHS：肘管綜合症','https://www.nth.nhs.uk/resources/hand-therapy-cubital-tunnel-syndrome'),
'uln':('MyHealth Devon：尺神經受壓','https://myhealth-devon.nhs.uk/my-condition/condition/ulnar-nerve-entrapment'),
'wrist':('NHS：手腕痛','https://www.nhs.uk/symptoms/hand-pain/wrist-pain/'),
'lpt':('Leicestershire NHS：手同手腕痛','https://www.leicspart.nhs.uk/wp-content/uploads/2026/04/LPT-CHSMSK05-Wrist-and-Hand-Pain.pdf')}
SZ={}
from PIL import Image;import glob
for p in glob.glob('/tmp/site/img/*.webp'):SZ[p.split('/')[-1][:-5]]=Image.open(p).size
im=lambda n,alt:f'<img src="img/{n}.webp" width="{SZ[n][0]}" height="{SZ[n][1]}" alt="{alt}" loading="lazy">'
B=lambda t:f'<span class="k b">藍色</span>{t}';OR=lambda t:f'<span class="k o">橙色</span>{t}';GR=lambda t:f'<span class="k g">綠色</span>{t}'
def pair(a,al,ac,b,bl,bc,cls='wide'):return f'<div class="figs {cls}"><figure>{im(a,al)}<figcaption>{ac}</figcaption></figure><figure class="an">{im(b,bl)}<figcaption>{bc}</figcaption></figure></div>'
def ex(t,figs,steps,dose):return f'<div class="ex"><h3>{t}</h3>{figs}<ol>{"".join(f"<li>{s}</li>" for s in steps)}</ol><p class="dose">{dose}</p></div>'
FLEX=pair('flex_s','右手伸直，手腕向上翹，左手將手指拉返向自己','紅色位應該有輕微拉感','flex_m','同一姿勢嘅肌肉同骨',B('屈肌群拉長緊'))
EXT=pair('ext_s','右手伸直，手腕向下屈，左手輕按手背','紅色位應該有輕微拉感','ext_m','同一姿勢嘅肌肉同骨',B('伸肌群拉長緊'))
fl=lambda d,t='拉前臂底':ex(t,FLEX,['手向前伸直，手掌向前，手指向上。','另一隻手將手掌同手指輕輕拉返向自己。','手腕保持正中，唔好歪向任何一邊。'],d)
et=lambda d,t='拉前臂面':ex(t,EXT,['手向前伸直，手掌向下，手腕放鬆垂低。','另一隻手放喺手背，輕輕向自己身體方向按。','有輕微拉感就停，唔使按到盡。'],d)
def strip(ks):
    N={'straight':('手指伸直','straight'),'hook':('鈎手：大關節直，手指屈','hook'),'fist':('握拳','fist'),'table':('枱面：淨係屈大關節','table'),'sfist':('指尖貼掌心，尾節伸直','sfist')}
    return '<div class="figs strip">'+''.join(f'<figure>{im("g_"+N[k][1],N[k][0])}<figcaption>{i}. {N[k][0]}</figcaption></figure>' for i,k in enumerate(ks,1))+f'<figure class="an">{im("g_m","鈎手時嘅屈指肌腱")}<figcaption>{B("屈指肌腱滑動緊")}</figcaption></figure></div>'
GL=strip(['straight','hook','fist','table','sfist'])
def tri(ims):return '<div class="figs tri">'+''.join(f'<figure class="{c}">{im(n,a)}<figcaption>{t}</figcaption></figure>' for n,a,t,c in ims)+'</div>'
L=[
(1,'手腕拇指側','揸嘢、扭毛巾、抱 BB 時，拇指下面嗰邊手腕痛。常見原因係拇指腱鞘炎（De Quervain）。',
 [ex('拇指逐隻掂手指',tri([('opp2_s','拇指尖掂食指尖','由食指開始',''),('opp5_s','拇指尖掂尾指尖','慢慢去到尾指',''),('opp2_m','拇指側兩條肌腱',OR('呢兩條腱（APL、EPB）經過痛嗰度'),'an')]),['手腕保持直，放鬆。','拇指輕輕掂食指尖，再逐隻掂到尾指。','掂唔到尾指冇問題，去到舒服嘅位就返轉頭。'],'10 下。唔好做到痛。')],
 '唔好將拇指收入拳頭再向尾指側屈。呢個係用嚟測試嘅動作，會直接扯長痛嗰兩條腱。',
 '研究入面效果排得最前嘅係打類固醇針加固定拇指，唔係拉筋。所以做咗幾星期都冇好轉，就值得問醫生。',['ruh','nma']),
(2,'手腕尾指側','打字、扭門柄、撐起身時，尾指嗰邊手腕痛。可能同尺側伸腕肌腱（ECU）或者三角軟骨（TFCC）有關。',
 [ex('擲飛鏢動作',pair('dart_s','手腕由翹起慢慢郁到屈低','實色係起點，淡色係終點','dart_m','同一動作嘅肌肉同骨',GR('橈側伸腕肌，')+B('尺側屈腕肌')),['拇指向上，好似揸住支飛鏢。','起點：手腕向手背、向拇指側。','慢慢郁到終點：向手掌、向尾指側。幅度細，唔使力。'],'20 下 × 3 組，每日做'),
  ex('頂住唔郁',pair('ecu_s','左手由手背尾指邊輕推右手','左手輕推，右手頂住','ecu_m','尺側伸腕肌',OR('尺側伸腕肌（ECU）用力緊')),['拇指向上，手腕保持直。','另一隻手由手背尾指邊輕輕推。','頂住佢，手腕唔好郁。上一個動作唔痛先加呢個。'],'30 秒 × 5 次，每日做'),
  fl('10 秒 × 3 次，每日 2 至 3 次。如果痛係近手掌嗰面，就唔好做。')],
 '仲痛嘅時候，唔好拉「手腕向拇指側屈」同「手背向下壓」。兩個方向都會扯長 ECU，通常會更痛。',
 '頭兩個動作嘅劑量嚟自一個受傷後嘅復康計劃，只有 10 人完成，冇對照組。',['tfcc','ecu','golf']),
(3,'手腕背同手背','打字、揸滑鼠之後，手腕背或者手背攰同痛。',
 [et('先試 10 秒，舒服先加到 20 至 30 秒。2 至 3 次，每日 2 至 3 次')],
 '痛喺尾指嗰邊，請睇返第 2 個位置，唔好做呢個。用手掌撐地會痛，就暫時唔好做掌上壓同平板撐。',
 '我搵唔到專門針對手腕背痛嘅拉筋試驗。呢度用嘅係 NHS inform 嘅一般拉筋時間。手背有粒腫塊，請先俾醫生睇。',['inform','ten']),
(4,'手腕掌面，連拇指、食指、中指麻','夜晚或者揸電話時麻痺。可能係腕管綜合症，即係正中神經喺手腕被壓住。',
 [ex('肌腱滑動五式',GL,['手腕保持直，由手指伸直開始。','逐個手勢慢慢做，每個之間返返去伸直。','拇指放鬆，唔使用力握。'],'10 至 20 下，每日 2 至 3 次'),
  fl('10 至 20 下，輕輕拉就放，每日 2 至 3 次')],
 '做完會有輕微麻痺，應該好快退。越做越麻就停。',
 'Cochrane 回顧認為運動對腕管嘅證據有限，質素好低。有麻痺就應該見 GP，唔好淨係靠拉筋。',['cts','ctsc','wrist']),
(5,'拇指根','開樽蓋、扭鎖匙、撳電話時，拇指最底嗰個關節痛。常見係關節勞損。',
 [ex('打開虎口',pair('L_s','拇指同食指張開成直角','虎口張開成直角','L_m','拇指內收肌',B('拇指內收肌拉長緊'),'duo'),['手指伸直，拇指向外打開。','去到同食指差唔多成直角。','可以用另一隻手輕輕幫手，但拇指關節唔好向後反。'],'30 秒 × 3 次'),
  ex('C 字手',pair('C_s','手做成 C 字，好似揸住個波','好似揸住個波','C_m','拇指根肌肉',OR('拇指根肌肉用力緊'),'duo'),['手做成 C 字，拇指兩個關節微微屈。','拇指根輕輕用力，保持形狀。'],'5 至 10 秒 × 10 次，每日 3 次')],
 '唔好反覆揸波，亦唔好用力捏會痛嘅嘢。',
 '做完痛超過 3/10，或者 30 分鐘後仲未退，下次就做少啲。',['king','torb','devon']),
(6,'手掌心','揸嘢揸得耐，手掌緊同攰。',
 [ex('五指張開',pair('open_s','五指慢慢張開','五指張到最開','open_m','手掌同手指屈肌',B('屈指肌腱同手掌細肌拉開緊'),'duo'),['五隻手指慢慢張開，手掌攤平。','停一停，再放鬆。'],'20 至 30 秒 × 2 至 3 次，每日 2 至 3 次'),
  fl('20 至 30 秒 × 2 至 3 次，每日 2 至 3 次','連手指一齊拉')],
 '掌心有硬塊、凹陷或者一條硬筋，又或者手指伸唔直、手掌放唔平枱面，就唔好夾硬拉，去見 GP。可能係 Dupuytren。',
 '時間係 NHS inform 嘅一般拉筋建議，唔係手掌痛嘅專門研究。',['inform','dup']),
(7,'手指關節','朝早手指僵硬，握拳唔舒服。',
 [ex('張開，再握拳','<div class="figs duo"><figure>'+im('open_s','五指張開')+'<figcaption>1. 慢慢張開，停 1 秒</figcaption></figure><figure>'+im('g_fist','輕輕握拳')+'<figcaption>2. 輕輕握拳</figcaption></figure></div>',['手浸喺暖水入面做會舒服啲。','手指同拇指慢慢張開，停 1 秒。','再輕輕握拳，唔使握實。'],'重複做 1 分鐘')],
 '關節又紅又熱又腫，就唔好拉。',
 'Cochrane 回顧：運動令手部關節炎嘅痛平均減少約 0.5 分（10 分滿分），證據質素低，效果亦未能長期維持。兩隻手都痛，兼且朝早僵硬得好緊要，請盡快聯絡 GP。',['devon','oa','lpt']),
(8,'手指卡住（扳機指）','手指屈咗之後彈唔返直，手指根掌面有粒痛點。',
 [ex('肌腱滑動',GL,['第一組：伸直 → 鈎手 → 握拳。','第二組：伸直 → 枱面 → 指尖貼掌心。','慢慢做，卡住就停喺嗰度。'],'每組 10 下，每日 4 至 5 次')],
 '手指鎖死咗，唔好夾硬扳直。',
 '可能要 12 星期先見效。一直冇好轉，或者影響日常生活，就去見 GP。',['trig']),
(9,'前臂底同手肘內側','握嘢、打高爾夫、拎重嘢之後，前臂底痛。',
 [fl('10 秒 × 3 次，每日 2 至 3 次')],
 '拉嘅時候手指發麻，就放鬆返啲或者停。','拉完有少少酸係正常，放手後應該退返。',['golf']),
(10,'前臂面同手肘外側','揸滑鼠、打字、拎水樽時，手肘外側痛。常見係網球肘。',
 [et('10 秒 × 3 次，每日 2 至 3 次')],
 '痛喺手腕尾指側嘅話，唔好做呢個。',
 '有回顧發現，喺家居拉筋之上再加力量訓練，未見到額外好處。拉筋同力量訓練邊個好啲，仲未有答案。',['ten','optima']),
(11,'尾指同無名指麻','手肘屈得耐，或者手踭撐枱之後，尾指同無名指麻。可能係尺神經被壓住。',
 [],'呢個位置唔好用力拉。神經唔係肌肉，硬拉會更加麻。',
 '先做呢三樣：手踭唔好撐枱；講電話用免提，唔好長期屈住手肘；瞓覺時手盡量伸直。持續麻痺、手冇力，或者拇指同食指之間嘅肌肉變薄，要盡快見醫生。症狀超過 6 星期都要見 GP。',['cub','uln']),
]
def pins(m):return ''.join(f'<a class="pin" href="#p{n}" style="left:{x}%;top:{y}%" aria-label="{n}. {next(l[1] for l in L if str(l[0])==n)}">{n}</a>' for n,(x,y) in PIN[m].items())
def link(k):t,u=S[k];return f'<a href="{u}">{t}</a>'
sec=''.join(f'''<section id="p{n}"><h2><span class="num">{n}</span>{t}</h2><p>{d}</p>{"".join(e)}
<p class="no"><strong>唔好做：</strong>{no}</p><p class="ev"><strong>要知：</strong>{ev}</p><p class="src">出處：{"、".join(link(k) for k in src)}</p><p class="top"><a href="#map">返去揀位置</a></p></section>''' for n,t,d,e,no,ev,src in L)
nav=''.join(f'<li><a href="#p{l[0]}"><span class="num">{l[0]}</span>{l[1]}</a></li>' for l in L)
CSS='''
:root{color-scheme:light dark;--bg:#fff;--fg:#1d2329;--mut:#59636d;--pan:#f1f4f6;--line:#d9dfe4;--acc:#0b5cad;--bad:#a8231a;--badbg:#fdf0ee;--b:#0b5cad;--o:#a85500;--g:#1b7a35}
@media(prefers-color-scheme:dark){:root{--bg:#14181c;--fg:#e8ecef;--mut:#a3adb6;--pan:#1f252b;--line:#343c44;--acc:#7db8f2;--bad:#ff9d92;--badbg:#33201e;--b:#6fb4f5;--o:#f5ae52;--g:#6fd08a}}
*{box-sizing:border-box}html{scroll-behavior:smooth}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.65 system-ui,-apple-system,"PingFang HK","Noto Sans HK","Noto Sans TC","Microsoft JhengHei",sans-serif}
main,header,footer{max-width:860px;margin:auto;padding:0 20px}header{padding-top:36px}h1{font-size:2rem;line-height:1.25;margin:0 0 .4em}h2{font-size:1.5rem;line-height:1.3;margin:0 0 .5em;display:flex;gap:.5em;align-items:center}h3{font-size:1.15rem;margin:0 0 .6em}
a{color:var(--acc)}.num{display:inline-grid;place-items:center;flex:none;min-width:1.75em;height:1.75em;border-radius:50%;background:var(--acc);color:var(--bg);font-size:.85em;font-weight:600}
.maps{display:grid;grid-template-columns:1fr 1fr;gap:12px;background:var(--pan);border-radius:12px;padding:12px}.map{position:relative;margin:0;max-width:340px;justify-self:center;width:100%}.map>div{position:relative}.map img{display:block;width:100%;height:auto}.map figcaption{text-align:center}
.pin{position:absolute;transform:translate(-50%,-50%);width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#0b5cad;color:#fff;font-weight:700;font-size:16px;text-decoration:none;border:2px solid #fff}.pin:focus-visible,a:focus-visible{outline:3px solid var(--o);outline-offset:2px}
.list{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:4px 16px}.list a{display:flex;gap:.6em;align-items:center;padding:8px 0;text-decoration:none;color:var(--fg);line-height:1.3}
section{padding:36px 0 8px;border-top:1px solid var(--line);margin-top:28px;scroll-margin-top:0}.ex{margin:22px 0 28px}
.figs{display:grid;gap:10px}.wide{grid-template-columns:1fr 1fr}.duo{grid-template-columns:1fr 1fr;max-width:560px}.tri{grid-template-columns:repeat(3,1fr);max-width:680px}.strip{grid-template-columns:repeat(6,1fr)}
figure{margin:0}.figs figure{background:var(--pan);border-radius:10px;padding:10px;display:flex;flex-direction:column;justify-content:space-between}.figs img{display:block;width:100%;height:auto;margin:auto 0}
figcaption{font-size:.85rem;line-height:1.45;color:var(--mut);padding-top:8px}.k{font-weight:700;margin-right:.35em}.k.b{color:var(--b)}.k.o{color:var(--o)}.k.g{color:var(--g)}
ol{padding-left:1.4em;margin:14px 0}.dose{font-weight:600;color:var(--acc);margin:0}.no{background:var(--badbg);border-radius:10px;padding:12px 16px}.no strong{color:var(--bad)}.src,.top,footer{font-size:.85rem;color:var(--mut)}
.stop{background:var(--badbg);border-radius:12px;padding:16px 20px;margin:24px 0}.stop h2{font-size:1.15rem;color:var(--bad)}.stop ul{margin:.4em 0;padding-left:1.3em}footer{border-top:1px solid var(--line);margin-top:40px;padding-top:20px;padding-bottom:48px}
@media(max-width:620px){body{font-size:17px}h1{font-size:1.65rem}.wide{grid-template-columns:1fr}.strip{grid-template-columns:repeat(3,1fr)}.tri{gap:6px}.tri figure,.strip figure{padding:6px}figcaption{font-size:.8rem}.pin{width:30px;height:30px;font-size:15px}.maps{gap:4px;padding:8px}}
'''
H=f'''<!DOCTYPE html><html lang="zh-HK"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>手邊度痛，點樣拉</title><meta name="description" content="11 個手部同前臂痛位，逐個睇拉筋方法、次數同要避開嘅動作。"><link rel="icon" href="data:,"><style>{CSS}</style></head><body>
<header><h1>手邊度痛，點樣拉</h1><p>撳返你痛嗰個位。每個位置都有動作圖、次數，同埋要避開嘅動作。圖用右手做例子。</p></header><main>
<div id="map" class="maps"><figure class="map"><div>{im("mapP","右手手掌面")}{pins("P")}</div><figcaption>手掌面</figcaption></figure><figure class="map"><div>{im("mapD","右手手背面")}{pins("D")}</div><figcaption>手背面</figcaption></figure></div>
<ul class="list">{nav}</ul>
<div class="stop"><h2>先睇呢度</h2><p>以下情況唔好自己拉，即刻求醫：</p><ul><li>跌親或者撞親之後痛、變形，或者郁唔到。</li><li>關節又紅又熱又腫，兼發燒。</li><li>隻手突然冇力或者冇感覺。</li><li>兩隻手都麻，兼且越嚟越笨手笨腳。</li></ul><p>自己處理 2 星期都冇好轉、越嚟越痛、成日翻發，或者有麻痺，就去見 GP。出處：{link("lpt")}、{link("wrist")}</p></div>
<p><strong>拉幾大力先啱？</strong>有輕微拉感就夠，唔好痛過 3/10。做完 30 分鐘內應該退返。第二朝痛咗，就減少次數或者停。</p>
{sec}</main>
<footer><p>呢版係一般資料，唔係診斷，亦唔可以代替醫生或者物理治療師。</p><p>皮膚模型：MakeHuman（CC0）。肌肉同骨：BodyParts3D，© The Database Center for Life Science，<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>，經 <a href="https://github.com/vinaysingh-05/human-atlas">Human Atlas</a> 同 @dagno/anatomy-model 整理，本頁已調整姿勢同顏色。</p><p>關節角度同手勢已經用 3D 模型度過，同文字描述一致。肌肉變形係簡化模型，只供示意。資料最後核對：2026 年 12 月 31 日。</p></footer></body></html>'''
open('/tmp/site/index.html','w').write(H)
