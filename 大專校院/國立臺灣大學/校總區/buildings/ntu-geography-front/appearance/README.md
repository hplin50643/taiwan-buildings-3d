# 臺大地理館前部：現版配色與工程資料

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="../display/front-current-640.webp" alt="正面斜視" width="240">](../display/front-current.webp)<br>正面斜視 | [<img src="../display/rear-current-640.webp" alt="背面斜視" width="240">](../display/rear-current.webp)<br>背面斜視 | [<img src="../display/elevation-current-640.webp" alt="正立面" width="240">](../display/elevation-current.webp)<br>正立面 |
| [<img src="../display/top-current-640.webp" alt="頂視" width="240">](../display/top-current.webp)<br>頂視 |  |  |

沿用原 **2,702 三角面／1,189 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

[表面色 3MF](ntugeog-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自核對臺大官方[斜照 5824](https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5824.JPG)、[正面 5825](https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5825.JPG)與[正面近照 5826](https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5826.JPG)。三照 EXIF DateTimeOriginal 分別為 2010-10-09 15:16:42／15:17:17／15:17:39；時鐘與時區未獨立核實，2010-12-31 是修改日期，不當拍攝日。原圖 336×448，支持大材料分區，不支持精確 RGB 與細部磚縫。[來源覆核與雜湊](qa/source-review.json)，歷史照片不代表 2026 現況，原照不入包。

- 正面實牆及原凸窗檯帶淡奶油；僅五條上部凹背採低飽和灰藍玻璃，原粗窗梃深銀灰。保留原五條窗帶節奏，不依照片補層數、細分窗或窗簾。
- 門廊與兩柱灰混凝土，門廊蓋板頂按同一構件作有界材料延伸，不宣稱俯視證實；不烘焙污漬，不加棚頂植栽。
- 底層凹口混合入口、實牆與受遮擋窗，整組保持中性，不能全部當玻璃。原地面、階梯保留中性色代理，不畫草地或花臺。
- 兩端、背面及主屋頂中性，原鄰棟省略與目測進深不改。不增空調、字牌、欄杆或庭院設施。
- 原 STL、建模腳本、原場景及歷史 QA 不變；本版不是新增幾何，不宣稱實體列印成功。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[舊版 SHA256](SHA256SUMS)只供歷史查閱，不能驗證後續修訂

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 94.5 × 117 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

## 2026-11-14 有限外觀修正｜模型交付版

來源：臺大官方 https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5824.JPG 、https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5825.JPG 、https://homepage.ntu.edu.tw/~cpo/2010photo/S/S42/IMG_5826.JPG 。三張當次336×448原幅已核對，正面後兩照支持入口短階灰族，推車/植栽遮局部。EXIF2010-10-09時鐘/時區未核，2010-12-31為修改時間非拍攝年；不宣稱2026現況。照片不入包。

僅現有三個外露階踏/前立6完整域12面，0→新5 #959B95/.88灰族近似，其他2690面與原5材保持。原generator加5階但前2被z4.2平台聯集吞沒，現在mesh只i2/3/4外露，首立面僅z4.2..4.35。此粗代理不等實際級數/寬深/鼻緣測繪，不藉配色修幾何；遮擋部分僅同短階有界近似，不稱逐面直接見。平台/裙/側返/後立面/地坪/花臺不染，不認證石種或精測色。

原五條上窗帶與底層混合凹口、門廊蓋板頂同構件有界延伸限制保持；未見主屋頂/側背不擴。原 STL／OBJ 及歷史工程 QA 保留，兩份根說明已整合，OBJ只保持不重建，外觀核驗不等製造/實印認證。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔與本說明；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

現版共有 6 個顯示材質（含未知中性色）；以上保留段落的材質數與舊 QA 結果屬歷史版本，現版以當前 palette.json／face-materials.json 為準，不代表封閉分色實體或列印認證。

大圖為從現版模型核對的無損 WebP，點縮圖可看原尺寸。原 PNG 見[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/922426308552f668f757c851ddb79c06ceeb1b67/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-geography-front/appearance/previews)；歷史證據不作現版校驗。 [現版公開檔案校驗](../PUBLIC-MODEL-SHA256SUMS) · [展示校驗](../display/SHA256SUMS)。
