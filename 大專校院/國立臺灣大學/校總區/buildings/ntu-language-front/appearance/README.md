# 臺大語文大樓前部：現行 6 材質外觀版

沿用原 **2,004 三角面／996 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
|[<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 |[<img src="display/rear-640.webp" alt="背面（未確認區域維持中性）" width="240">](previews/rear.webp)<br>背面（未確認區域維持中性） | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視 |  |  |

[表面色 3MF](ntulang-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自核對臺大華語教學單位[斜前照](https://cld.liberal.ntu.edu.tw/images/NTULanguageCenter_02.jpg)與[正面照](https://homepage.ntu.edu.tw/~cld222/images/NTULanguageCenter_01.jpg)，再核對臺大官方[6013](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N74/IMG_6013.JPG)及[6014](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N74/IMG_6014.JPG)。CLD 兩照無 EXIF 拍攝日，不從路徑推日期；另兩照 EXIF DateTimeOriginal 為 2010-10-16 14:32:45／14:33:40，時區與時鐘未獨立核實。[來源覆核與雜湊](qa/source-review.json)，不同年份外觀不可混稱 2026 現況，原照不入包。

- **只有原既有水平灰帶之間兩區 z23.5–40、43.5–60 的完整正面三角面採淡橘褐磚色**。核對 72+60=132 面皆不跨兩區邊界；不依重心裁色，也不新增分面。
- 原水平與窄垂直結構帶灰洗石代理；離散窗凹背灰綠、原窗框銀白。上層深大凹灣未充分分出真窗與實牆，整片中性，不當玻璃。
- **底層牆與門廊柱混合磚／灰石腳，頂層牆帶混合磚／灰高簷而缺少確定分面，因此全部保持中性**，不能把灰腳吞成橘磚。這些空白是刻意保守，不是實景灰牆還原。
- 門廊拱梁與棚板灰色；棚頂按同一構件有界材料延伸，非俯視照片證實。拱孔保持原開放幾何，不填成玻璃。原階梯在早期版本為中性；現行局部近似詳見下節。
- 未知側後、主屋頂中性，不增植栽爬藤、設備、字牌或鄰棟。原 STL 位元／面序、原腳本、場景及歷史 QA 不變，不增加模型數、不宣稱實體列印成功。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行逐檔 SHA-256](SHA256SUMS) · [固定歷史清單（非現版）](https://github.com/hplin50643/taiwan-buildings-3d/blob/ce79f5e06c6773a29ea025f6d1dbf051f347217c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-language-front/appearance/SHA256SUMS)

[交換／拓撲 QA（現版）](qa-step-continuation/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯（現版）](qa-step-continuation/scene-validation.json) · [渲染記錄（現版）](qa-step-continuation/render-manifest.json) · [歷史版獨立重建](https://github.com/hplin50643/taiwan-buildings-3d/blob/ce79f5e06c6773a29ea025f6d1dbf051f347217c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-language-front/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 94 × 83.5 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版
僅原5階踏/前立10完整域28面由中性改近似灰#989D95/.88，其餘1976面及原5材保持。頂踏原矩形扣柱足與入口cut，殘餘15.1mm²，不是完整平台；中央原缺口保留，不補門牆間缺口。原5級與尺寸是粗代理，非石種或校準色；柱腳、裙、後立及地面不染。CLD來源無拍攝EXIF，CPO2010 EXIF未獨立驗時。
現版共6種材質（含本次新增灰族）；原 5 種材質與原中性範圍為早期版描述，本次只以本節明列的有限面域更新。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

## 展示圖與校驗

四張圖已從現行外觀模型重繪核對。點縮圖可放大為無失真原尺寸 WebP；[圖片校驗與固定歷史來源](display/preview-proof.json)記錄原 PNG 和像素雜湊。重繪請在暫存副本執行，生成的 PNG 不需提交。在本資料夾可用 `sha256sum -c SHA256SUMS`；安裝 Pillow 後可執行 `python verify_display.py` 驗證圖片。
