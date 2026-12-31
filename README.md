# 邊度痛，點樣拉

全身 13 個痛位，加手部 11 個，再加下肢 52 條肌肉逐條睇。每個位置有 3D 動作圖、肌肉圖、次數、要避開嘅動作同出處。

- `index.html`：全身
- `hand.html`：手、手腕同前臂
- `legs.html`：下肢 52 條肌肉同 16 個拉筋動作
- `trunk.html`：軀幹、頸、膊頭同上臂 79 條肌肉同 16 個拉筋動作（3 條細肌肉係按課本描述自己畫，未經解剖老師核對）
- `forearm.html`：前臂同手 30 條肌肉同 9 個動作
- `head.html`：頭面、耳、脷同喉嚨 69 條肌肉同 5 個動作
- `pelvis.html`：盆底 10 條肌肉同放鬆方法
- `tendons.html`：14 條肌腱，寫明應該拉筋定係練力
- `fascia.html`: 24 塊筋膜同 10 條筋膜線（文字喺 `source/fascia/fascia_data.py`）
- `img/`：圖（`b_` 開頭係全身，`l_` 係下肢拉筋，`m_` 係肌肉位置）
- `source/body/`：全身姿勢、渲染、驗證同砌頁程式
- `source/legs/`：下肢姿勢、量度、驗證同砌頁程式
- `source/trunk/`：軀幹姿勢、量度、驗證同砌頁程式（改文字用 `trunk_data.py`，再行 `site_trunk.py`）
- `source/forearm/`：前臂同手姿勢、量度、驗證同砌頁程式（改文字用 `fore_data.py`，再行 `site_fore.py`）
- `source/head/`：頭面同盆底位置圖、下巴量度（`jaw.py bad` 一定要報錯）同砌頁程式（改文字用 `head_data.py`，再行 `site_head.py`）
- `source/tendons/`：肌腱位置圖、練力姿勢同砌頁程式（改文字用 `tendon_data.py`，再行 `site_tendon.py`）
- `source/hand/`：手部程式

驗證：`source/body/check_body.py` 由輸出嘅 3D 模型度返關節角度、手部接觸同肌肉長度，結果喺 `check_ok.txt`。加 `bad` 會特登將全部姿勢換成企直，應該要報錯，結果喺 `check_bad.txt`。

下肢：`source/legs/check_legs.py` 查手腳接觸同關節角度（`check_ok.txt`，特登整錯嘅結果喺 `check_bad.txt`），`legmeas.py` 量度每條肌肉喺每個動作拉長幾多（`lengths.txt`）。係電腦模型同企直比較，唔係真人量度。

程式入面嘅路徑係當時工作環境嘅，要重跑就要自己裝返 Blender（`bpy`）同模型檔。

呢版係一般資料，唔係診斷。

## 鳴謝

- 皮膚模型：MakeHuman（CC0）
- 肌肉同骨：BodyParts3D，© The Database Center for Life Science，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，經 [Human Atlas](https://github.com/vinaysingh-05/human-atlas) 同 `@dagno/anatomy-model` 整理。已調整姿勢同顏色。
- 下肢圖（`l_*_a`、`m_*`）：改自 [Z-Anatomy](https://www.z-anatomy.com/)（CC BY-SA 4.0）同 BodyParts3D（CC BY 4.0）。呢啲圖以 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 發佈。
