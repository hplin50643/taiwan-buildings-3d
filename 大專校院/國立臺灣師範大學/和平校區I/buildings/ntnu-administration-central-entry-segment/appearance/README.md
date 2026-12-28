# 師大行政大樓中央入口段：六材質外觀版

沿用原 **5,292 三角面／2,466 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背視：頂冠補色，人工裁切面維持中性" width="240">](previews/rear.webp)<br>背視：頂冠補色，人工裁切面維持中性 | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |  |

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](display/preview-proof.json)包含原 PNG 與固定歷史檔案。 [原版渲染記錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/d3c82c510d61b15901c90654a3d2731b1caff6c4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%B8%AB%E7%AF%84%E5%A4%A7%E5%AD%B8/%E5%92%8C%E5%B9%B3%E6%A0%A1%E5%8D%80I/buildings/ntnu-administration-central-entry-segment/appearance/qa/continuous-crest-render-manifest.json)仍以原 PNG 核對。若需重建畫面，先複製整套至暫存，在暫存的模型根目錄執行原渲染命令，再從現行發布的 appearance 目錄執行 `python verify_display.py --replay <暫存的appearance目錄>`（需 Pillow）。中間 PNG 不必加入儲存庫。

[表面色 3MF](ntnuadmin-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 2026-11-17 中央頂冠連續材質補色（目前版）

中央凸窗上方頂冠的前側原為灰石 `#B2AE98`；本版將同一頂冠的41個側／背垂直三角面補為相同色號。這是**同構件材質連續的合理推估**，不是新的側後照片證實或石種鑑定。水平頂面、後方低山牆、整段兩端及背面人工裁切面都不擴色。

原STL、5,292個三角面的座標與面序完全保留；僅41面改色，其他5,251面指派不變。材質面數依序為中性671、紅棕磚172、灰石1115、奶白窗框3233、玻璃36、底座65。[本版驗證](qa/continuous-crest-verification.json) · [本版來源包](continuous-crest-source.zip)。仍為中央入口局部段，不代表整棟完成。

重建目前版：`python appearance/source/build_continuous_crest.py`，`blender -b -t 2 -P appearance/source/render_continuous_crest.py`。下方舊版範圍與QA保留為歷史記錄；本次未重做歷史層檢、切片或實體列印。

## 歷史版來源與配色邊界

親自查看師大 [校園導覽行政大樓頁](https://pr.ntnu.edu.tw/reception/index.php?parent_id=560) 所附 [官方正面照片](https://pr.ntnu.edu.tw/archive/image/010.jpg)。照片未帶可用拍攝時間；導覽頁更新日 2011-06-07 不是拍攝日期，**不宣稱 2026 現況**。照片不隨包散布。

- 範圍僅原「中央入口＋兩側成對窗段」，不是整棟行政大樓。正面原牆平面紅棕磚色；既有立柱與層間帶灰褐石材代理。照片交錯磚石塊未在原網格逐塊分離，因此不捏造交錯白石紋。
- 中央凸窗正面與斜側面、既有菱形／簡化四瓣花裝飾、窗間石條、拱門飾緣灰褐色；菱形裝飾不是玻璃。原都鐸拱仍為穿透開口，不補成黑色門板。
- 只將可分離的原窗外框、中梃與橫梃設為淡奶白；正面窗凹背低彩度玻璃。斜側小窗凹背未可靠單獨登錄，保留石色近似，不宣稱完整玻璃面已復原。
- 歷史初版中央頂冠只配可見前側立面石色；屋頂水平面、後方低山牆、背面及裁切短端保持中性。原簡化窗框及立面比例不更動，不增添細百葉、冷氣、字樣、欄杆或設備。
- 石色是觀察材質分類，不是石種鑑定。照片受光與老化影響，色值未校準；不將樹影、雨痕烘焙成材質。展示底板不是現地地坪。

[原幾何與來源界線](../README.md) · [本次來源覆核](qa/source-review.json)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[逐檔 SHA256](SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 58 × 94 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是六個封閉分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。
