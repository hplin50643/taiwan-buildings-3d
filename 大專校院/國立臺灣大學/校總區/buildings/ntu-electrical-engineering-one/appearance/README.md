# 臺大電機一館（主要前棟）：外觀與重建

沿用原 **3,740 三角面／1,760 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

[查看現行四個視角與原尺寸 WebP](../README.md#模型預覽)。

[表面色 3MF](ntuee1-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 歷史七材質基準：來源與配色邊界

親自核對臺大官方[斜前外觀 5756](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5756.JPG)、[入口近照 5757](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5757.JPG)與[屏牆近照 5758](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5758.JPG)。三照 EXIF DateTimeOriginal 分別為 2010-10-09 14:05:04／14:05:46／14:05:52；時區與時鐘未獨立核實，2011 修改時間不當拍攝日。原圖僅 400×300 或 300×400，支持材料家族而非細漆面與校準 RGB。[來源覆核與雜湊](qa/source-review.json)，不代表 2026 現況，第三方原照不入包。

- 正面淡奶黃磁磚牆與既有窄凸柱，粗化屏牆灰白；原照片屏牆細密曲折圖案與窄黃磚分隔條，原網格均未重現，**本版保留整體粗方孔白屏代理並明列省略黃磚細分隔，不捏造細紋或文字**。
- 原屏牆是背襯淺孔，孔底中性灰代表幾何限制，**不是玻璃、不是穿透孔，也不烘焙照片陰影**。真正三層窗的離散凹背才灰綠，原十字窗框銀灰。
- 雨棚側面、棚底與可見前／右屋簷側面灰混凝土；雨棚頂按同一構件作有界材料延伸，不宣稱頂面照片證實。主屋頂中性。
- 右端照片可見但原素面缺少實際窗列，兩端、背面及混合入口後牆中性，不添新窗、不把入口凹背全當玻璃。
- 原 STL、場景、建模腳本、粗化孔樣及歷史 QA 不變，不增模型數、不宣稱實體列印成功。

[原幾何與歷史來源限制](../README.zh-TW.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. 在暫存副本執行（生成 PNG 與 QA，不提交）：`blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[當前交付校驗](../PUBLIC-MODEL-SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 65 × 43.2 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版

來源：臺大官方斜前外觀 https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5756.JPG 、入口近照 https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5757.JPG 、屏牆 https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5758.JPG 。本次重新取回並全幅核對，入口近照為灰階主證；另外兩照定位立面與屏牆，不代替階梯細部證據。照片僅400×300/300×400，EXIF2010-10-09時鐘/時區未核，2011修改時間非拍攝年，不宣稱2026現況；原照不入包。

僅原下三階踏面與前立面6完整域12面，0→新7 #92978F/.88灰族近似，其餘3728面和原7材不變。原4級的級數/寬深為粗代理，不宣稱實際逐級測繪或同石種；照片兩端與最低部分裁切，細淺鼻緣未建。最上階及接柱/門前平台不染，側裙/地坪不染，不新增幾何。淺灰族為背景近似而非校準RGB，不把陰影烘焙成黑色。

原粗屏牆省略細黃磚分隔，盲孔非玻璃/穿孔；原雨棚頂同構件延續及側牆缺窗限制保持。不新增主屋頂或深門背色。原 STL／OBJ 與歷史工程 QA 保留，OBJ只保持不重建，外觀核驗不代表製造/實印認證。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔與本說明；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

現版共有 8 個顯示材質（含未知中性色）；以上保留段落的材質數與舊 QA 結果屬歷史版本，現版以當前 palette.json／face-materials.json 為準，不代表封閉分色實體或列印認證。

現行四視角與模型使用[公開校驗](../PUBLIC-MODEL-SHA256SUMS)。[早期校驗清單的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/20835ad9932eb9e3cb516a0ca2182e106e5012ac/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-electrical-engineering-one/appearance/SHA256SUMS)不代表現行版本。
