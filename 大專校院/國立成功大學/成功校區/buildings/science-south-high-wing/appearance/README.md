# 成大理學南高棟百葉構件限定配色：二材質外觀版

沿用原 **5,324 三角面／2,664 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp) | [<img src="display/rear-640.webp" alt="背側" width="240">](display/rear.webp) | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp) |
| 正面 | 背側 | 正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp) |  |  |
| 俯視 |  |  |

點圖可看原尺寸；[目前圖檔的校驗與重繪](display/README.md)。

[表面色 3MF](nckuscisouth-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親看成大官方校園 GIS 三張完整照片，核對原單色網格、預覽與生成器。[精確 URL、SHA、完整解碼及日期](qa/source-review.json)。[38126 正面](https://db.nckumap.ncku.edu.tw/nckugis/public/uploadfiles.htm?action=listImg&q=38126)為 800 × 600 日照，直接支持綠色百葉；38122 空拍及 38123 端部只核對同一 L 型高棟／端形，不冒稱也拍到綠百葉。模型只含理學南高棟，不含共同低入口或北高棟。

- 僅 150 個原獨立厚百葉盒、1,320 個原完整面採低飽和綠色；逐盒三頂點範圍及表面平面定位，沒有新增切面。原粗條的上下與側面依同構材質作有界延伸，不聲稱照片逐面皆可見。
- 實景百葉為較寬而密的整片細葉，原模型每組只留五支粗短條，左右配置也為概略節奏；配色仍保留這項簡化，不新增完整綠背板、不把間隔或白箱框一起染綠，不宣稱百葉密度／排布逐片復原。
- 原突出箱框保持中性；其大凹背是開放走廊與混合背牆，不當整片玻璃。其他窗背、低層磚／米色混牆、入口、端部、屋頂及未知面中性。中性色不是實景灰色還原，本版僅已識別百葉構件的材料研究。
- nested Original／Digitized／root Modified 在各照片內相同：38126 為 2018-10-04 11:07:07，38123 為同日 11:01:19，38122 為 2018-09-26 14:46:15。這是檔案 metadata，未獨立鑑定；不將檢查日或網頁路徑當拍攝日，不宣稱 2026 現況。來源照片私用、不入包。
- 原 STL 位元、座標、面序、建模腳本與歷史 QA 不變；不增加文字、設備、欄杆、植栽或紋理，未做實體列印測試。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現版逐檔 SHA256](../PUBLIC-MODEL-SHA256SUMS)；[較早原始清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/0cd5d204cc86b521e9bd65d7cc9450c2eb0c3908/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/science-south-high-wing/appearance/SHA256SUMS)不作現版校驗

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [早期渲染記錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/0cd5d204cc86b521e9bd65d7cc9450c2eb0c3908/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/science-south-high-wing/appearance/qa/render-manifest.json)；[現版像素及渲染證據](display/render-proof.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 132 × 119 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正（重新建置交付版）

# Third front frame background

Only lowest-row third frame complete front ring48faces to new2 #C4C6BD/.88. Original two shaders and green coarse louvres unchanged. Architect image2 front grey-white family is distinguishable; grouped closed green leaves within selected frame, open corridor in adjacent right frame. Do not paint deep backing, sides, underside or other frames. Original26mm wide coarse box and five strips not per-box survey. No calibrated color or material certification. Six current images have no EXIF capture dates; page2013start/2018completion and upload path2024/footer2026 are not shutter dates. Historical QA/manufacturing limits preserved.

Original four native1200 CPU48; no OBJ/root checksum. Original ZIP6 exact. Current fullplane BFS verifier/requirements included.

# Public references

- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9301.jpg
- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9302.jpg
- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9303-scaled.jpg
- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9304-scaled.jpg
- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9305.jpg
- https://eds-tw.com/wp-content/uploads/2024/08/%E5%A2%83%E5%90%91-%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%9306.jpg
- https://eds-tw.com/eds_projects/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8%E7%90%86%E5%AD%B8%E9%99%A2%E5%A4%A7%E6%A8%93/

Architect2 selected front ring only; no private evidence hashes.

現版共 3 個顯示材質（含未知中性色）。上方原材質數、面域與QA描述為歷史版本，僅由本節有限範圍更新。本版是重新建置，不是尋回遺失草稿；不新增幾何或擴充補色範圍。

本節提及原ZIP/QA/校驗數目屬歷史記錄，不是現版ZIP清單。現版ZIP僅含原STL、必要舊建置與渲染程式、三支現版包裝／驗證程式、requirements-current.txt與本README及授權說明（如原有）。完整來源研究、照片、私人審核與廣泛校驗清單不公開。PUBLIC-MODEL-SHA256SUMS僅核當前交付產品；原QA不替代當前驗證。

現版命令：`python -B appearance/source/build_current.py`、`python -B appearance/source/verify_current.py`、`blender -b -t 4 --python-exit-code 1 --python appearance/source/render_current.py`。依requirements-current.txt安裝必要依賴。直接執行舊builder會重建歷史配色。包裝程式僅執行固定本地舊程式，新增材質時只替換新材質粗糙度運算；寫模型、材質、場景、原視角PNG與當前本地QA。歷史報告先保存再還原；原不存在時只刪該次產生的舊名報告。不進行網路或憑證操作。

> 現行預覽請依 [WebP 校驗](../../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/science-south-high-wing/appearance/README.md)。
