# 音樂館圓廳段：六材質外觀版

沿用原 **3,598 三角面／1,801 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背面與未知屋頂保持中性" width="240">](previews/rear.webp)<br>背面與未知屋頂保持中性 | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |  |

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](display/preview-proof.json)包含原 PNG 與固定歷史檔案。 [本版重繪紀錄](display/render-replay.json) · [本版場景核驗](display/scene-replay.json)記錄來源 PNG 的尺寸與檔案雜湊。若需重建畫面，先複製整套至暫存，在暫存的模型根目錄執行原渲染命令，再從現行發布的 appearance 目錄執行 `python verify_display.py --replay <暫存的appearance目錄>`（需 Pillow）。中間 PNG 不必加入儲存庫。

[表面色 3MF](nptu-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自查看屏東大學官方圖庫、總務處提供的[音樂館 2](https://gallery.nptu.edu.tw/var/file/37/1037/gallery/28/1928/gallery_1928_4214315_75118.jpg)及[音樂館 1](https://gallery.nptu.edu.tw/var/file/37/1037/gallery/28/1928/gallery_1928_9073369_41739.jpg)。本次另讀取內嵌 EXIF：兩圖 DateTimeOriginal 分別為 **2019-07-19 07:50:46** 與 **2016-10-30 09:36:33**；時區未載、未獨立驗證，不等同校方確認的拍攝日。Photoshop 修改時間另為 2019 年，不拿修改時間當原始拍攝時間。原 sources.json 的未明拍攝日記錄保留作歷史紀錄，本次 EXIF 覆核另列 QA；不宣稱 2026 現況。照片不隨模型或備份散布。

- 登錄圓廳前方：粉米色牆面、灰藍凹曲窗、灰色既有水平窗帶、米白長肋及放大的柱頭、米白圓形頂緣立面。色值未校正，不代表建材標準色。
- 中央原招牌牆是**連續粉米色實牆，不是玻璃**；沒有加入金色字樣、招牌文字或新紋飾。玻璃只給原凹格背面，不透明展示代理，不模擬室內或反射天空。
- 服務塔只登錄可見側面與短前面為粉米色，原側窗背面灰藍；其他塔面與相連短接塊保持中性。
- 圓廳後側、屋頂平面保留中性；白色只限頂緣可見立面，不把未見屋頂畫成白色或新增板縫、設備。
- 既有柱頭與曲窗尺度仍是原簡化，不補細窗梃、污漬、植栽或光影。低台基為灰色代理，展示底板不是現場草地／花圃。
- 模型仍只有圓廳與短服務塔段，不包含兩側教學翼、室外樓梯或獨立表演廳。

[原完整來源](../sources.json) · [原幾何與年代界線](../README.md) · [本次來源與 EXIF 覆核](qa/source-review.json)

## 重建與核驗

重繪只在暫存副本執行；先備妥 `appearance/previews` 與 `appearance/qa-rim-continuation` 資料夾，勿將輸出的 PNG 或場景覆寫至發布包。

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行校驗](../PUBLIC-MODEL-SHA256SUMS) · [前版清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%B8%AB%E6%A0%A1%E5%8D%80/buildings/nptu-music-hall-rotunda-segment/appearance/SHA256SUMS)

[前版交換／拓撲 QA](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%B8%AB%E6%A0%A1%E5%8D%80/buildings/nptu-music-hall-rotunda-segment/appearance/qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[現行 Blender 存讀與編輯](display/scene-replay.json) · [前版 PNG 渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%B8%AB%E6%A0%A1%E5%8D%80/buildings/nptu-music-hall-rotunda-segment/appearance/qa/render-manifest.json) · [前版獨立重建紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%B8%AB%E6%A0%A1%E5%8D%80/buildings/nptu-music-hall-rotunda-segment/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 125 × 77.8 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是六個封閉分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；長立肋、放大柱頭、曲面凹窗及圓形挑簷仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

## 2026-11-13 有限外觀修正｜模型交付版
# 音樂館白冠緣端點有限補色

官方圖庫原幅：
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/28/1928/gallery_1928_4214315_75118.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/28/1928/gallery_1928_9073369_41739.jpg

兩視角可辨連續白冠垂直緣。僅原登錄角界兩個120邊圓柱facet（−180..−177及12..15度，z65.8..69）完整4面，其中2既白保持，2未知改既有白2 #CDCEC1/.78。僅狹小端點同構件有界推估，不是逐點相機標定，也非因混色標籤直接判錯。全三角原凸矩形支承，不分割新界。

原6材與其餘3596面保持；後鄰facet、冠底整圈221面、頂面112面、塔面、玻璃與台基不變。原半徑/比例/柱頭皆粗代理，未建接縫/字樣/風化。標準視圖差異極小，不宣稱大幅改善。2019-07-19與2016-10-30 EXIF時間未獨立鑑定，修改日期非拍日，不認證2026現況；只圓廳與短服務塔。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。
