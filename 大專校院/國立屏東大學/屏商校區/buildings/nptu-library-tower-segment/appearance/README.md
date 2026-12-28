# 屏東大學屏商圖資大樓主塔段限定配色：五材質外觀版

沿用原 **3,066 三角面／1,535 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背面保持中性" width="240">](previews/rear.webp)<br>背面保持中性 | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |  |

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](display/preview-proof.json)包含原 PNG 與固定歷史檔案。 [本版重繪紀錄](display/render-replay.json) · [本版場景核驗](display/scene-replay.json)記錄來源 PNG 的尺寸與檔案雜湊。若需重建畫面，先複製整套至暫存，在暫存的模型根目錄執行原渲染命令，再從現行發布的 appearance 目錄執行 `python verify_display.py --replay <暫存的appearance目錄>`（需 Pillow）。中間 PNG 不必加入儲存庫。

[表面色 3MF](nptutower-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親看屏東大學官方三張完整圖資大樓照片、原單色網格與生成器。[精確 URL、SHA 與日期欄](qa/source-review.json)。相機 Original 為 2019-06-28 12:18:43／12:16:15、2019-06-11 11:14:57；根修改欄 2019-07-05／06-21 不是攝影日期。不宣稱 2026 現況。照片僅私有研究，不入公開包。

- 模型是主塔與部分低裙樓，不是整個圖資複合館。正面原獨立白牆、明確離散的高層前／左窗凹底、頂層藍綠玻璃與中央高凹槽玻璃條採低飽和代理。粗化窗凹未畫實景細窗梃，不宣稱完整玻璃材質或透光度。
- 中央凹槽最低一條是遮屏／實面，不染玻璃；高層凹槽白牆與頂底面不是玻璃。僅五排明確高窗凹底與其轉角回面著色。
- 頂冠僅照片支持的前與左垂直棕色簷邊著色，未知頂面、右邊及背邊中性，不將整屋頂染棕。
- 左側大牆三角跨上部白牆與下部棕白帶，保留整片中性；低裙樓、入口、雨棚含未分界的棕白及遮擋，全部中性。中性不是實景灰色還原，不能由窗口顏色推遍牆身。未見背面及右側同樣中性。
- 不加細灰磚縫、文字招牌、細玻璃網格、植栽或其他建物。不改三角面、外形、STL 或歷史 QA，未做實體列印測試。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

重繪只在暫存副本執行；先備妥 `appearance/previews` 與 `appearance/qa-screen-continuation` 資料夾，勿將輸出的 PNG 或場景覆寫至發布包。

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行校驗](../PUBLIC-MODEL-SHA256SUMS) · [前版清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/0e73830fbd1d02cdd3e439727d6700ac0debb0d4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%95%86%E6%A0%A1%E5%8D%80/buildings/nptu-library-tower-segment/appearance/SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[現行 Blender 存讀與編輯](display/scene-replay.json) · [前版 PNG 渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/0e73830fbd1d02cdd3e439727d6700ac0debb0d4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%95%86%E6%A0%A1%E5%8D%80/buildings/nptu-library-tower-segment/appearance/qa/render-manifest.json) · [前版獨立重建紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/0e73830fbd1d02cdd3e439727d6700ac0debb0d4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%95%86%E6%A0%A1%E5%8D%80/buildings/nptu-library-tower-segment/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 124 × 135.9 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

## 2026-11-13 有限外觀修正｜模型交付版
# 屏大主塔最低灰格屏背景近似

官方校園圖庫原圖：
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/19/1919/gallery_1919_4250078_69810.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/19/1919/gallery_1919_4619315_69810.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/19/1919/gallery_1919_6137097_52207.jpg

僅最低獨立凹背完整兩面作 #929892/.88 近似中性灰屏背景，不是玻璃或透明材，也不認證真實同質屏材。細格、亮框、孔隙未建；維持原粗矩形，不新增界線。四周 return、白帶、上層玻璃、左混材牆與屋頂均不動。原5材與其餘3064面保持。2019歷史照片與修改日期分開，不認證2026現況。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。
