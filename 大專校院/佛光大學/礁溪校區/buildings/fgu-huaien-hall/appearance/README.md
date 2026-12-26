# 懷恩館｜原網格限定配色

| 材質 | 顯示近似色 | 原面數 | 範圍 |
|---|---|---:|---|
| 白色膜帽 | `#E8E8E3` | 22,216 | 符合原帽頂輪廓的朝外上表面；不含環頂小平臺 |
| 灰色屋面環 | `#919592` | 384 | 灰色直立鎖邊金屬斜環；不含垂直簷口、底面、內填或頂環 |
| 反射玻璃的暗藍灰外觀 | `#46545A` | 240 | 僅 6 個已對位窗組、每組 5 列的原凹槽背面 |
| 未確認／中性占位 | `#B9B9B4` | 14,030 | 其餘全部原面；**不是認定現場牆、柱或地面為此色** |

只選入口左側 3 個清楚窗組與另一側環廊 3 個清楚窗組。樹葉遮擋、邊界未明及其他未對位窗組不作對稱外推。窗框、斜柱、凹槽側壁、入口背牆、全部牆面、地形底座及未見底面均保留未知中性。[逐面清單](face-materials.json)、[來源／窗組對位](source-registration.json)可查每一組的來源、角度、列範圍及原面編號。

這是既有縮尺近似模型上的有界對位，不是相機標定或逐扇門窗測繪；原模型的 32 分格與 5 列分格均未修改。灰環資料由施工商技術頁與完成屋面照片相互支持；膜帽以白天完工影像為準。D010／D011 的露桁架施工影像不作完工顏色依據；夜間燈光及活動平面圖的標示色也不作建材顏色。

## 來源與限制

[來源網址與年代口徑](sources.json)涵蓋校方地面照片、2010／2021 分割歷史對照、施工商 D012、校方介紹 PDF 白天空拍與無障礙 PDF 橫幅。色碼只是未校色的顏色家族近似，不能當成材料規格、玻璃透光率、膜材化學成分、反射率或 2026 現況。

不附第三方照片、PDF 或貼圖；沒有新增接縫、告示、燈光、窗片、地景或幾何。帽形、輪廓、柱位、簡化欄杆與地形的既有限制仍見[原模型說明](../README.md)。屋面細密陰影來自原始三角化／起伏與預覽照明，不是新增材質紋理。

## 預覽

| 東南側 | 背面 | 頂視 |
|---|---|---|
| ![東南側](previews/front.webp) | ![背面](previews/rear.webp) | ![頂視](previews/top.webp) |
| 正面低視角 | 背面低視角 | 東側 |
| ![正面低視角](previews/front-low.webp) | ![背面低視角](previews/rear-low.webp) | ![東側](previews/east.webp) |
| 西側 | 前窗細節 | 環廊窗細節 |
| ![西側](previews/west.webp) | ![前窗細節](previews/glazing-front-detail.webp) | ![環廊窗細節](previews/glazing-gallery-detail.webp) |

## 本次單一環廊斜柱同材質延續

僅將既有 90 度環廊斜柱的兩側與內向面共 6 個完整原三角延用原淡灰卡其材質 4（#B7B4A0）。原外向兩面及其餘 22,840 個已色面不變；五槽材料、玻璃對位、原理由與原 36,870 三角／18,371 點、STL 座標面序均保留。不是替其餘 31 柱、牆、門窗或地形統一上色。

以原柱中心軸 (0,28.6,6.35) 至 (0,30,13.85) 設計公尺建立局部座標，三個 ±0.45m 側平面逐面核對全部三頂點、有限柱長與外法向。原可見段被水平面切至模型 z=17.9…30.1mm；每側兩原三角構成完整四頂點面，面積約 22.339316 mm²，合計約 67.017948 mm²。端部接觸面不塗、不切三角、不改厚度或曲面。

本輪重看施工商 S3 完成屋面時期原照及校方 S1 地面照，支持淺灰卡其柱族；特定 90 度柱的對位本來就是近似。本次同柱側面與內向面明示為同構件材質延續推論，不是每面獨立照片確證。拍攝日期不明，施工現場狀態不等於 2026 現況；顏色未校正，非材料規格。私人參考圖片不隨公開包。

新版 QA 為 `qa-continuous-column/`；歷史 `qa/`、舊 SHA256SUMS 與 MANIFEST 保留原 bytes，僅代表原版本，現版請用 `CONTINUATION-SHA256SUMS`。新重建：`python appearance/source/build_continuous_column.py`，再執行 `export_continuous_3mf.py`；Blender 使用原 `render_appearance.py -- --render`、新版 `verify_continuous_scene.py`；PNG 去 metadata 後執行 `verify_continuous_package.py`。`rebuild-continuous-source.zip` 可孤立精確重建網格、逐面材料與 3MF，不含照片。原製造、懸挑、薄件與未實體試印限制不變。

場景僅在 unknown_policy 原完整文字後追加同一 90 度柱側面與內向面 6 個原面的材質延續推論，明示其他柱、牆、玻璃及接觸面不變；其餘原屬性、全部材質定義與幾何不變。隱私修訂副本的 PRIVACY-REPAIR-SHA256SUMS 留存為該階段記錄；本次完整交付以根 PUBLIC-MODEL-SHA256SUMS 校驗。

## 前版說明與保留限制

本版在既有的佛光大學懷恩館外觀近似上，加入有來源約束的**面材質**；不是重建幾何、實測復原或完整實景塗裝。

## 可下載與編修

- [scene.blend](scene.blend)：可編修的原三角面與 4 個材質槽；每面保留 `original_stl_face_id`。
- [fgu-huaien-hall-materials.3mf](fgu-huaien-hall-materials.3mf)：真正的逐面 base-material 指派，不是只有縮圖或物件名稱。
- [原 model.stl](../model.stl)：仍為原檔，不承載顏色，SHA256 `95974eb366614bb7caffeba43a5e0ae52cdb971668c51a385de9cc5f46be13e9`。
- 尺寸仍為 **150 × 144 × 47.60 mm**，約 1:500；36,870 個原三角面，座標、面順序、繞向與幾何保持不變。

## 這些顏色代表什麼


9 張圖均繪製交付的同一份原網格與面材質；Workbench 中性工作室照明，並非照片級或色彩校正的現場再現。

## 重建與檢查

所需：Python 3、NumPy、lib3mf 2.5.0、Blender 4.3.2。從建築資料夾執行：

```sh
python appearance/source/build_appearance.py
python appearance/source/export_3mf.py
blender -b -t 4 --factory-startup --python appearance/source/render_appearance.py -- --render
python appearance/source/strip_png_metadata.py appearance/previews
blender -b appearance/scene.blend --python appearance/source/verify_scene.py
python appearance/source/verify_package.py
```

各主要腳本接受 `--out NEW_DIRECTORY`，會建立輸出目錄；建立面材質時可用 `--stl model.stl` 指定原檔。其餘腳本讀取同一輸出目錄。所有輸入均須是上述固定 SHA256 的原 STL，不能以其他網格冒充。

[原網格一致性](qa/original-mesh-identity.json)、[3MF 嚴格讀回與材質編修](qa/3mf-strict-roundtrip.json)、[Blend 編修／儲存／重開](qa/blend-edit-reopen.json)、[包與拓撲檢查](qa/package-verification.json)、[乾淨重建](qa/rebuild-verification.json)、[目視核對](qa/visual-review.json)可供覆核。

交付 3MF XML 使用原 float32 座標的精確十進位表示。lib3mf 預設寫出再讀回的獨立測試有最高 **0.00000763 mm** 格式化差異，面順序與材質完全一致；這不隱藏為逐位元一致。原 STL、交付 Blend 與交付 3MF 幾何仍精確一致。

本次只驗證原幾何保留、封閉邊、材質與檔案可編修性。**未作實際切片、支撐／工具路徑檢查或實體試印**；原懸挑、簷板、門廊與縮尺薄件風險不因上色消失。不同軟體、印表機或耗材未必支援或保留 3MF 面顏色。


## 2026-11-13 有限外觀修正｜模型交付版

原四材及所有已著色範圍保持；新增第五槽#B7B4A0/.78，只原90度環廊斜柱外向完整2面，其他36868面不動。這是S3淺灰卡其柱家族在原支持環廊範圍的有界近似，非逐柱相機標定、材種測定或2026現況；不塗側背底、不改32柱粗代理。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔與本說明；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

> 現行預覽請依 [WebP 校驗](../../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E4%BD%9B%E5%85%89%E5%A4%A7%E5%AD%B8/%E7%A4%81%E6%BA%AA%E6%A0%A1%E5%8D%80/buildings/fgu-huaien-hall/appearance/README.md)。
