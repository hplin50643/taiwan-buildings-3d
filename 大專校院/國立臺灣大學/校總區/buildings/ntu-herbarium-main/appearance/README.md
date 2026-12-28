# 臺大植物標本館主館：現行 8 材質外觀版

沿用原 **13,176 三角面／6,300 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
|[<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 |[<img src="display/rear-640.webp" alt="庭園面（已見區配色，高窗凹背中性）" width="240">](previews/rear.webp)<br>庭園面（已見區配色，高窗凹背中性） | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視 |  |  |

[表面色 3MF](herbarium-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自查看 [Open House 2024 館舍頁](https://www.opentaipei.org/house/2024CNTUH) 的 [入口照片](https://www.opentaipei.org/photodata/OP2024_014_001.webp)、[臺北市官方街側照片](https://www-ws.gov.taipei/001/Upload/851/relpic/64106/9440316/09881886-3aba-49e0-ae22-205833b14cc9.jpg)，以及 [原攝影者 Wilhelm Chang 的庭園側照片](https://www.wilhelmchang.com/zh/ntu-herbarium/)。活動年份不等於拍攝日期，影像時間未獨立核實，不宣稱 2026 現況；原照片不隨包散布。

- 只登錄原主館，不含溫室、乾燥室及連廊。可見街側與庭園長牆為低彩度赭棕磚色；不把庭園照片夕陽映成亮橘牆色。原拱框、層帶及雨遮為灰色石／混凝土代理。
- **高拱窗整片凹背保留中性色，並非實景材質還原。** 實景下段為實心灰石裙板、上段才是玻璃；原凹背三角面由 z24 跨到約 z53，缺少可分離界線。不切分 STL、不畫假對角線，也不把石裙染成整片玻璃，因此本版不宣稱復原高窗玻璃／石裙分界。
- 可分離原高窗橫梃／直梃為暗棕灰色，原直梃下伸與實景石裙不同仍保留、不是新加實景窗格。下層小矩形窗的原凹背才使用低彩度玻璃。原簡化分格不新增鐵網、開窗角度或窗簾。
- 原街側主入口凹背與三支梃條為暖木色代理；照片門上半有玻璃，但原背面沒有可靠分區，因此不捏造玻璃分界或招牌文字。原階梯在早期版本為中性；現行局部近似詳見下節。
- 庭園原突出入口前面磚色、上拱框灰色，門凹背中性而非藍玻璃；原突出量及高度仍屬歷史幾何近似，不藉顏色宣稱精確復原。
- 屋頂平面、兩窄端與未登錄突出側面中性；照片只露瓦緣，不足推定原簡化平頂的實際材料。低基座只配既有細帶，不新增整條石基高度。
- 色值未校準，樹影、日照斑、冷氣、告示、自行車、藤蔓及庭園不納入。展示底板不是現地地坪；所有原幾何與歷史 QA 保留。

[原幾何與來源界線](../README.md) · [本次來源覆核](qa/source-review.json)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行逐檔 SHA-256](SHA256SUMS) · [固定歷史清單（非現版）](https://github.com/hplin50643/taiwan-buildings-3d/blob/ce79f5e06c6773a29ea025f6d1dbf051f347217c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-herbarium-main/appearance/SHA256SUMS)

[交換／拓撲 QA（現版）](qa-step-continuation/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯（現版）](qa-step-continuation/scene-validation.json) · [渲染記錄（現版）](qa-step-continuation/render-manifest.json) · [歷史版獨立重建](https://github.com/hplin50643/taiwan-buildings-3d/blob/ce79f5e06c6773a29ea025f6d1dbf051f347217c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-herbarium-main/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 79 × 61.5 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是分色封閉實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版

入口近照：https://www.opentaipei.org/photodata/OP2024_014_001.webp
臺北市官方街照：https://www-ws.gov.taipei/001/Upload/851/relpic/64106/9440316/09881886-3aba-49e0-ae22-205833b14cc9.jpg
庭園攝影者：https://www.wilhelmchang.com/zh/ntu-herbarium/
OpenHouse2024為活動年份，不等於拍攝年；來源拍攝日期未獨立核實，不宣稱2026現況。庭園圖不作正面階梯材料證據，照片不入包。

限原5階踏面與前立面10完整域20面，新增灰族7 #90958C/.88近似，不認證石種或精確測色。其餘13156面與原7材保持。原5級、寬深與鼻緣是粗代理，不宣稱逐級測繪；真實短階與右黑坡道、上方門前平台有別。第五踏只到原y−25.55，不延門牆y−19前的平台，不塗側裙/後面/地面，不補坡道或欄杆。

原高窗凹背跨石裙/玻璃缺界仍中性，原兩窄端/平屋頂/庭園突出側面及未建細格等限制保持。僅主館，不含溫室/乾燥室/連廊。原STL座標面序不改，原model.obj實際存在只保持，不執行geometry generator或重建OBJ。根README及README.zh-TW保持。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含原 STL、重建程式與依賴；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

現版共有 8 個顯示材質（含未知中性色）；未標為現版的技術紀錄屬歷史版本，現版以當前 palette.json／face-materials.json 為準，不代表封閉分色實體或列印認證。

## 展示圖與校驗

四張圖已從現行外觀模型重繪核對。點縮圖可放大為無失真原尺寸 WebP；[圖片校驗與固定歷史來源](display/preview-proof.json)記錄原 PNG 和像素雜湊。重繪請在暫存副本執行，生成的 PNG 不需提交。在本資料夾可用 `sha256sum -c SHA256SUMS`；安裝 Pillow 後可執行 `python verify_display.py` 驗證圖片。
