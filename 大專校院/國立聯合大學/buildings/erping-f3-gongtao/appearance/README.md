# 聯大二坪 F3 公弢樓：現行9材質外觀

沿用原 **7,840 三角面／3,776 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="../display/front-640.webp" alt="正面" width="240">](../display/front.webp)<br>正面 | [<img src="../display/rear-640.webp" alt="背面" width="240">](../display/rear.webp)<br>背面 | [<img src="../display/elevation-640.webp" alt="正立面" width="240">](../display/elevation.webp)<br>正立面 |
| [<img src="../display/top-640.webp" alt="頂視" width="240">](../display/top.webp)<br>頂視 |  |  |

[表面色 3MF](nuuf3-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自核對官方 [建築館／公弢樓相簿](https://secretary.nuu.edu.tw/p/132-1003-1100.php?Lang=zh-tw) 的公弢樓 [外觀 4](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_2269019_27329.jpg)與[外觀 5](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_9662340_27329.jpg)完整照片。EXIF 分別為 2025-02-28 12:21:23／12:22:12；2025-03-09 是修改日期而非拍攝日期。時區與拍攝日期未獨立核實，不代表 2026 現況。來源照片不隨包散布。

- 正面淺灰窗下牆／細結構柱、深灰直向格柵群、深色既有窗梃與灰藍凹背分開登記。照片中的較寬格柵柱，原幾何近似成大量厚直桿；保留並明示此差異，不為顏色改網格。
- 中央入口照片是奶油色關閉門／捲門，原凹背採奶油色，**不是玻璃**；原窗梃有部分穿越入口凹面，保留原幾何並同採奶油色，不假稱真實門面細節。入口深色側頰與灰石橫額不加金字、校徽、名稱。
- 原文件和腳本稱屋頂為太陽能棚，但本次兩張照片只清楚看到棚下金屬支架與底面，**不能獨立證實頂面為 PV 電池片**。原棚頂保持中性，不染深藍；只將可見支架代理為銀灰，不改原平棚或槽紋。
- 原平台未分出紅色鋪面邊界，保守中性，不用三角面重心切出虛假斜色塊。既有圓形刻線與階梯保留，不加樹木、管線、空調或鄰樓。
- 未見側／背面與屋頂保持中性。原 STL／面序／座標不變，不增加模型數，不宣稱物理列印成功。

[原幾何與歷史來源限制](../README.md) · [來源覆核](qa/source-review.json)

## 歷史版本的重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[舊校驗表](https://github.com/hplin50643/taiwan-buildings-3d/tree/a1b9e5c230381da8b9dd3701a79a67caf72a1c27/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/erping-f3-gongtao/appearance/SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 106 × 76.2 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是八個封閉分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 現行材質與重建

僅F3原模型入口五階中的上三階 i2–4 前立面完整域共6面，改用新灰8（#9DA29B，roughness .88）；不是實景最低三級。原8材質及所有踏面、側面和其他面不變。原平台7.8吞入i0大部，圓環切頂8.05干擾i1，兩階排除且不修復。所選三立面底8.5/9.15/9.8、頂9.15/9.8/10.45。原五粗階不代表真階數、鼻緣、接縫或顆粒。灰短階與下方褐長階/紅鋪地分開，不借鄰館證據。不改上平台、門、牌匾、踏面、側裙、前方褐長階/圓廣場、屋頂PV或側後；照片不證PV頂面，不能猜深藍。

僅外觀材料家族近似，非校準色或石種鑑定，不把影子烘成材質。公開照片非2026現況認證。原STL、幾何、面序、原視角與代表圖保持；面域非零浮點外逸/反缺如實保留。原歷史QA及製造限制仍適用。
# Official references

- https://secretary.nuu.edu.tw/p/132-1003-1100.php?Lang=zh-tw
- https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_2269019_27329.jpg
- https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_9662340_27329.jpg

Source1 F3 entrance stairs primary, source0 front auxiliary; no adjacent-building transfer.

現版共 9 個顯示材質（含未知中性色）。前節的舊建置流程與 QA 僅供重現歷史版本；現行模型未新增幾何。

本節提及原ZIP/QA/校驗數目屬歷史記錄，不是現版ZIP清單。現版ZIP僅含原STL、必要舊建置與渲染程式、三支現版包裝／驗證程式、requirements-current.txt與本README及授權說明（如原有）。完整來源研究、照片、私人審核與廣泛校驗清單不公開。PUBLIC-MODEL-SHA256SUMS僅核當前交付產品；原QA不替代當前驗證。

現行九材質版本重建：`python -B appearance/source/build_current.py`、`python -B appearance/source/verify_current.py`、`blender -b -t 4 --python-exit-code 1 --python appearance/source/render_current.py`。依requirements-current.txt安裝必要依賴。直接執行舊builder會重建歷史配色。包裝程式僅執行固定本地舊程式，新增材質時只替換新材質粗糙度運算；寫模型、材質、場景、原視角PNG與當前本地QA。歷史報告先保存再還原；原不存在時只刪該次產生的舊名報告。不進行網路或憑證操作。

[當前外觀文件與重建資產 SHA-256](SHA256SUMS) 核對此提交的檔案；早期 QA 與原校驗表保留歷史用途。

現行大圖可用 [WebP 與原圖像素對照](../display/archive-png.json) 校驗。在模型資料夾執行 `python display/verify_webp.py`（需 Pillow）。原四張彩色 PNG 與舊校驗表保留在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/a1b9e5c230381da8b9dd3701a79a67caf72a1c27/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/erping-f3-gongtao)，不再放在主分支。重繪請先在暫存副本建立 `appearance/previews`，再執行 `blender -b -t 4 --python-exit-code 1 -P appearance/source/render_current.py`，再以 `--replay-root /path/to/copy` 校對。
