## 本次72個遮陽盒垂直側面補色（原照片覆核與同構件近似）

重新親看瑞助營造原完整 _DSC9539 與 _DSC9542 兩角照片（SHA256 與既有來源覆核相同），可見凸盒垂直側面亦呈淺金米色百葉系統，與後方粉灰直牆不同。本版只將原 72 個遮陽盒左右側的 1,296 個原中性完整三角延伸既有淺金米色；144 組側面各含8或10面。先用146/150還原原生成器座標，每面全部頂點須共面於 x=-35+10i-4.85 或 -35+10i-1.15，並在 y=-14.05..-9.4、z=36.2+12j..40.6+12j 原盒範圍內。沒有把包圍盒內其他朝向一併染色。

原側面沒有實景細百葉刻紋，僅同系統粗表面代理，不補刻紋、不認證材質產品或測色。照片無確切拍攝日期，不稱2026現況；有遮蔽位置仍屬有界同構件推估。盒頂、盒底、接牆直柱、整片主牆、頂冠、低層混合長窗和模型截斷封閉面保持原樣。全部既有彩面保留；原14,100面／7,036頂點、座標與順序不變，其餘12,804面材質不變。

現版 QA 在 `qa-continuous-walls/`，舊 QA/來源/製造限制保留；下方舊版「盒側中性」僅由本節限定側面更新。由模型根目錄執行現行重建 `python appearance/source/build_continuous_walls.py`；交換核驗 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。歷史分類器會回復舊配色。ZIP不含第三方照片，未實體試印。

[原模型與歷史說明](../README.md)

## 原版歷史說明（下方統計為前版；本次只新增72個遮陽盒的1296個原側面）

# 北科先鋒大樓北向前段百葉與窗限定配色：四材質外觀版

沿用原 **14,100 三角面／7,036 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![正面與來源支持區域](display/front-640.webp)](previews/front.webp)<br>正面與來源支持區域 | [![原截段封閉面保持中性](display/rear-640.webp)](previews/rear.webp)<br>原截段封閉面保持中性 | [![正立面](display/elevation-640.webp)](previews/elevation.webp)<br>正立面 |
| [![頂視](display/top-640.webp)](previews/top.webp)<br>頂視 |  |  |

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](display/preview-proof.json)。

[表面色 3MF](ntutpioneer-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

這是**72 個遮陽盒前百葉與離散窗的限定配色**，不是整棟大樓或全部立面還原。親看瑞助營造工程頁三張完整實拍、原單色網格與生成器。[精確照片 URL、SHA、日期欄](qa/source-review.json)。三照均無 Original／修改日期，竣工 2020、驗收改名 2021、開幕 2022 僅為建築背景，不當攝影日或 2026 現況。原工程名「精勤樓」是新建先鋒大樓，不與拆除的舊精勤樓重複計數。

- 實際照片順序：`_DSC9539` 與 `_DSC9542` 是北向前側兩角；`_DSC9541` 是後側低層橘柱與停車入口，**不在此模型段內**，只用來排除擴色。這裡以原圖檔名澄清順序，不沿用舊來源文字的序號推測，也不新增橘柱。
- 72 個既有凸盒只有正面與原淺槽採低飽和淺金米色；盒頂、側面與接牆處保持中性，不以整盒包圍體積強染。原百葉粗化深槽的明暗由渲染產生，不畫實景細密金屬葉。
- 64 個既有離散窗真正凹底採灰綠代理，原獨立十字粗框採暗灰；不是透明玻璃物理模擬，也不複製天空反射。頂冠暗小孔未證實是玻璃，保持中性；下層門廳與長窗帶有未充分分離的實裙／玻璃，也中性。
- 主牆粉灰／米色、未知屋頂、近側小窗、短回折面不擴色。平整後面是原截段封閉面，不是建築背立面，維持中性。照片後半棟、第二懸挑箱與設備不在模型中。
- 原生成器整體縮放為 150/146；分類先還原至原坐標再作每面三頂點範圍核對，不改 STL 座標或細分面。不增字樣、植栽、細窗格或光電板，原外形與歷史 QA 保留，未做實體列印測試。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[逐檔 SHA256](SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [渲染記錄](qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 106.85 × 53.42 × 150 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

請在暫存副本從模型根目錄以 Blender 4.3.2 執行 `appearance/source/render_continuous_walls.py`，再用發布版的 `python appearance/verify_display.py --replay <暫存 appearance 目錄>`（需 Pillow）核對無失真 WebP 的 RGBA；重繪的中間 PNG 不入庫。 [遷移前說明與驗證紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/140e60dfdad4512c5278e8f86814b6d81f37bc6d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80%EF%BC%88%E5%8D%97%E6%A0%A1%E5%8D%80%EF%BC%89/buildings/ntut-pioneer-north-section/appearance/README.md)。
