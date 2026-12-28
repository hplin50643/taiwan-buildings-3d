# 臺大地質科學館三層前棟：現行 8 材質外觀版

沿用原 **15,292 三角面／7,648 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
|[<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 |[<img src="display/rear-640.webp" alt="背面（未確認區域維持中性）" width="240">](previews/rear.webp)<br>背面（未確認區域維持中性） | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視 |  |  |

[表面色 3MF](geology-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自查看臺大 [校園建築影像索引](https://homepage.ntu.edu.tw/~cpo/about_campus_archeitectureimage_S.html) 的 [S22 正面](https://homepage.ntu.edu.tw/~cpo/2010photo/S/S22/IMG_5857.JPG) 與 [入口](https://homepage.ntu.edu.tw/~cpo/2010photo/S/S22/IMG_5858.JPG)。內嵌 EXIF DateTimeOriginal 為 **2010-10-09**，時間未獨立核實；這是歷史影像，不宣稱 2026 現況。照片不隨包散布。

- 只配色原三層前棟，並不含舊標本館、後方建築群或校園環境。正面磚填充牆為紅棕色，原垂直與水平結構帶為淡灰色。
- 原三排深拱罩外緣、側面與內緣為偏白預鑄構件代理；只把原凹格後壁設為低彩度玻璃，**不能把深拱罩內緣染成玻璃或黑洞**。窗罩形狀與厚化程度完全保留原近似。
- 原中央曲線雨遮灰色、原入口窗梃灰色，原門凹背低彩度玻璃；沒有增加門把、門牌或新的玻璃分格。原屋緣齒狀構件淡灰色。
- 背面、兩短端及未見屋頂平面保持中性；不以正面窗列推定背面，也不新增屋頂設備。原階梯在早期版本為中性，現行局部近似詳見下節；底板只是展示底板。
- 灰白／磚／玻璃都是未校準視覺分類，並非材料化驗或逐塊實測；樹影、冷氣與污漬不烘焙進表面色。所有尺寸、窗數和幾何仍為原模型近似。

[原幾何與來源界線](../README.md) · [本次來源覆核](qa/source-review.json)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行逐檔 SHA-256](SHA256SUMS) · [固定歷史清單（非現版）](https://github.com/hplin50643/taiwan-buildings-3d/blob/9f11a8a5a29a6b5319930f33bdc3ec128e4f267e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-geology-front/appearance/SHA256SUMS)

[交換／拓撲 QA（現版）](qa-step-continuation/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯（現版）](qa-step-continuation/scene-validation.json) · [渲染記錄（現版）](qa-step-continuation/render-manifest.json) · [歷史版獨立重建](https://github.com/hplin50643/taiwan-buildings-3d/blob/9f11a8a5a29a6b5319930f33bdc3ec128e4f267e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-geology-front/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 72 × 48 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是分色封閉實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版

來源：臺大官方 https://homepage.ntu.edu.tw/~cpo/2010photo/S/S22/IMG_5857.JPG 與 https://homepage.ntu.edu.tw/~cpo/2010photo/S/S22/IMG_5858.JPG 。兩張當次448×336原幅均實看，入口短階灰族與紅色地坪/植台/門玻璃分開。EXIF2010-10-09時鐘/時區未獨立核實，不宣稱2026現況；原照不入包。

僅原4階踏面與前立面8完整域16面，0→新7 #969A92/.88灰族近似，其他15276面與原7材保持。原4級寬深/鼻緣為粗代理，非實際逐級測繪、石種或校準色。頂踏只到y−23.95，不補到門牆y−15.5間未建過渡；側裙/後立/展示底座不染，不用照片陰影判塗裝。

原三層前棟範圍不含舊標本小屋/後方群。既有深拱罩非玻璃、灰雨遮/門梃與屋緣齒構保持，未見兩端/背/主頂不推色。原STL/OBJ及兩份根README/歷史工程QA保留；OBJ只保持不重建，外觀QA不等製造/實印認證。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含原 STL、重建程式與依賴；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

現版共有 8 個顯示材質（含未知中性色）；未標為現版的技術紀錄屬歷史版本，現版以當前 palette.json／face-materials.json 為準，不代表封閉分色實體或列印認證。

## 展示圖與校驗

四張圖已從現行外觀模型重繪核對。點縮圖可放大為無失真原尺寸 WebP；[圖片校驗與固定歷史來源](display/preview-proof.json)記錄原 PNG 和像素雜湊。重繪請在暫存副本執行，生成的 PNG 不需提交。在本資料夾可用 `sha256sum -c SHA256SUMS`；安裝 Pillow 後可執行 `python verify_display.py` 驗證圖片。
