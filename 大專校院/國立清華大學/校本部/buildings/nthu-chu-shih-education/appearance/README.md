## 本次低白附樓小窗垂直窗頰補色（同構件推估）

僅四扇原離散小窗的左右垂直窗頰延伸既有暖白，共 8 個矩形、16 面。每面全頂點受原窗開口 x=51/60±1.4、y=-59..-58、z=9..12/19..22 限制。窗玻璃背、水平窗台／窗頭均不動，不新增面或材質。

這是同構件連續性推估，不是新增照片實證或 2026 現況核實，不宣稱精確窗框產品或測色。高塔磚灰帶混材整面、院內窗裙混玻璃、低廳磚肋全部保持原樣；原第一肋左側已配兩面亦保留。原 10,606 面／5,103 頂點與面序不變，其餘 10,590 面材質保留。

現行 QA 見 `qa-continuous-walls/`；舊 QA 與來源限制保留。重建 `python appearance/source/build_continuous_walls.py`；交換核驗 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。直接用歷史分類器會回復舊配色。ZIP 不含第三方照片，未做實體試印。

# 清華竹師教育學院大樓有限配色：六材質外觀版

沿用原 **10,606 三角面／5,103 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![正面](display/front-640.webp)](previews/front.webp)<br>正面 | [![背面（背牆中性、原鋼桁構件有限補色）](display/rear-640.webp)](previews/rear.webp)<br>背面（背牆中性、原鋼桁構件有限補色） | [![正立面](display/elevation-640.webp)](previews/elevation.webp)<br>正立面 |
| [![頂視](display/top-640.webp)](previews/top.webp)<br>頂視 |  |  |

[表面色 3MF](nthuchushi-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親看清華官方校史檔案 PDF 第 6 頁兩張完工外觀（俯視、院內）及原單色網格與生成器。[來源與 PDF 雜湊](qa/source-review.json)。圖說 2024 年 5 月竣工是事件時間，文件建立／修改時間也不是照片拍攝日；拍攝日期未知，不宣稱 2026 現況。PDF 與來源照片私有研究，不放入包。

- 左端與頂部原鋼柱／橫桁／斜桁採低飽和紅鋼色，僅完整原構件，構件側背表面採同材料有界延伸；實景細穿孔網不存在原網格，留空不填。
- 低前廳可辨識的正面與左側為暖赭磚，突出肋僅可定位前面染磚，未確認側面中性；俯視直接支持其銀灰肋狀屋頂上面。右端低白附樓正／右側及離散小窗背可註冊，院內已分結構面與突出框採暖白。
- 高右塔實景磚牆含多條灰橫帶，原只少量刻線且側牆沒有分界，因此整片高塔牆保守中性，不將其一律染磚。此中性色不代表實景還原。
- 院內長窗凹背、左端高窗帶含綠色及米白不透明窗裙與玻璃，原未分界，保持中性而非全玻璃。原粗窗梃、簡化層次／比例保留，不新增玻璃隔板或設備。
- 未見屋頂／背牆及底板中性；低廳金屬屋頂是來源可見例外。不增加紅網、文字、車、人、園景或內部配置；配色不代表結構或製造驗證。

[原幾何與歷史來源限制](../README.md)

## 基底版本歷史重建（非現行配色）

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[逐檔 SHA256](SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 140 × 112.4 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版

# 清華竹師教育學院大樓：第一低廳凸片左側磚族近似

官方開幕報導 https://www.nthu.edu.tw/hotNews/content/1233 與照片 https://www.nthu.edu.tw/images/hotNews_176103474464.jpg 支持低廳第一凸片左側磚族的有限近似。另兩官圖 https://www.nthu.edu.tw/images/hotNews_176103474491.jpg 與 https://www.nthu.edu.tw/images/hotNews_176103474494.jpg 僅輔助其他立面與身分，不替代此面證據。2025-10-21報導日期不是已驗證快門日期，不稱2026實況。

只原面10406/10407，x=-1、y=-66.5..-63.5、z=5..28的完整69mm²左側矩形，0→既有warm_ochre_low_hall_brick2 #AB855B/.78。原6材與其他10604面保持。不依黑陰影取新材，不以已配色前面代替圖證；不擴頂底、右側、其他凸片或全立面。原凸片數量、尺寸及深度是粗代理，非逐點標定，照片透視、遮蔽與陰影限制保留。

原U形正交簡化、長窗背混不透明填板及玻璃、後立面未驗證、長紅鋼桁架跨距與薄邊支撐風險保留。本次不修改幾何，不認證實際材料產品或測色，不作新切片或製造放行。原STL/OBJ/根hash-manifest.json/README.zh-TW及歷史QA保持；OBJ只保留不重建。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔；若原ZIP含README則同步本說明。歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

現版共有 6 個顯示材質（含未知中性色）；上方舊材質總數、舊中性範圍與 QA 為歷史描述，僅由本節有限範圍更新，非分色實體或製造認證。

展示圖取自現行側背補色模型；點圖可開啟原尺寸無失真 WebP。如需重新校驗，先以現行 Blender 腳本在暫存工作副本生成 PNG，再執行 `appearance/source/verify_display.py`（從模型目錄），比對 WebP 的解碼像素。[預覽與歷史校驗紀錄](display/preview-proof.json)。
