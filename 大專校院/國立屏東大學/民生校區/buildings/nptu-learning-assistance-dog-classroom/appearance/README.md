# 屏大學習輔助犬訓練教室主屋有限配色：六材質外觀版

沿用原 **1,788 三角面／888 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背牆中性／來源支持屋坡" width="240">](previews/rear.webp)<br>背牆中性／來源支持屋坡 | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |  |

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](display/preview-proof.json)包含原 PNG 與固定歷史檔案。 [原版渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-learning-assistance-dog-classroom/appearance/qa/render-manifest.json)記錄來源 PNG 的尺寸與檔案雜湊。若需重建畫面，先複製整套至暫存，在暫存的模型根目錄執行原渲染命令，再從現行發布的 appearance 目錄執行 `python verify_display.py --replay <暫存的appearance目錄>`（需 Pillow）。中間 PNG 不必加入儲存庫。

[表面色 3MF](nptudog-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親看屏東大學官方圖庫三張完整照片、原單色網格及生成器。[精確 URL、SHA 與日期欄](qa/source-review.json)。相機 Original 自報分別為 2018-10-09、2019-06-28、2018-10-11，未獨立認證；首張 2019-06-21 是修改日，不是拍攝日。原文件 2016 完工敘述也非照片日期，不聲稱 2026 現況。相簿中心／犬舍／訓練教室標籤是同一主屋，不重算三棟。原照私有研究，不入包。

- 來源可註冊正面、右端橫板牆與四廊柱採暖白，不烘焙樹葉反光成綠漆。紅磚只放原已分離且稍凸出的前／右端基腳垂直帶，不把門、柱、平台或全部低處染紅。
- 主屋兩坡、前廊與後伸小屋原斜屋面上表面、棱帽及原前簷保護條採深灰；**右端三角山牆是白側板，不是屋面**。未新增黑色山牆飾邊、瓦縫或金屬波紋。未見左山牆及各屋底面保守中性。
- 前六個與右端兩個原窗凹背採低飽和灰綠玻璃／紗網區代理，不宣稱逐窗框精確重建。兩門凹背混白實板、玻璃或開口而保留中性，不能整片染藍玻璃。後方圍籬遮擋的小窗、牆面與原未分磚腳留中性。
- 來源支持後伸斜屋頂；原布林量體有一段水平牆頂穿出斜屋面，該未吻合斜坡的平頂長條保持中性，未改幾何或假稱完整屋坡。牆窗沒有同等證據，不因屋頂可見就連同背牆上色。原平台與簡化階梯採灰色；底板中性，不模擬草地與道路。
- 只賦原完整三角面，無切面／外形變動。無圍籬、招牌、人物、動物、樹、管線或網格外細節新增；是既有模型有限外觀改善，不是新幾何或實測還原。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

重繪只在暫存副本執行；先備妥 `appearance/previews` 與 `appearance/qa` 資料夾，勿將輸出的 PNG 或場景覆寫至發布包。

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[逐檔 SHA256](SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [前版 PNG 渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-learning-assistance-dog-classroom/appearance/qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 118 × 49.8 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。
