# 邊度痛，點樣拉

全身 13 個痛位，加手部 11 個。每個位置有 3D 動作圖、肌肉圖、次數、要避開嘅動作同出處。

- `index.html`：全身
- `hand.html`：手、手腕同前臂
- `img/`：圖（`b_` 開頭係全身）
- `source/body/`：全身姿勢、渲染、驗證同砌頁程式
- `source/hand/`：手部程式

驗證：`source/body/check_body.py` 由輸出嘅 3D 模型度返關節角度、手部接觸同肌肉長度，結果喺 `check_ok.txt`。加 `bad` 會特登將全部姿勢換成企直，應該要報錯，結果喺 `check_bad.txt`。

程式入面嘅路徑係當時工作環境嘅，要重跑就要自己裝返 Blender（`bpy`）同模型檔。

呢版係一般資料，唔係診斷。

## 鳴謝

- 皮膚模型：MakeHuman（CC0）
- 肌肉同骨：BodyParts3D，© The Database Center for Life Science，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，經 [Human Atlas](https://github.com/vinaysingh-05/human-atlas) 同 `@dagno/anatomy-model` 整理。已調整姿勢同顏色。
