# 萬能科技大學管理大樓（G）

**本次只補右側主牆，非全棟彩色。** 所有 1,714 個原三角與原 STL 不變。模型右側主牆 90 面使用未校準的砂米色代理 `#B5A075`，其餘 1,624 面維持原暖中性展示色。

[原 STL（無色）](model.stl) · [新版逐面材色 3MF](side-color-20261120/model-colored.3mf) · [新版 Blender 場景](side-color-20261120/scene.blend)

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

模型預覽

</th>
<th width="33.33%" align="center">

模型預覽

</th>
<th width="33.33%" align="center">

模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a2fca2c50274dd02b53bcf58.webp" alt="補色後右側總覽" width="240">](display/right-overview.webp)<br>補色後右側總覽

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/64380fb4b2fd3ec9c0827de6.webp" alt="補色後右側細節" width="240">](display/right-wall-detail.webp)<br>補色後右側細節

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

兩張都來自上方的現行 Blender 補色模型。點圖可開啟 1000 × 800 無損 WebP。[展示圖核對](display/render-proof.json)記錄渲染來源與像素校驗；[歷史補色對照與中性代表圖](https://github.com/hplin50643/taiwan-buildings-3d/blob/3ccd9dbf48c89145910b6a5a36721f7067f710cf/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%90%AC%E8%83%BD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/vnu-management-g/README.md#補色前後對照)僅供技術追溯。現行版改用無損 WebP 校驗；兩張補色後 PNG 已移出目前版本，原圖及其雜湊可由上述固定歷史版本查閱。

## 本次上色範圍與限制

- [校方原照](https://www.vnu.edu.tw/images/campus/map23.png) 僅 190×143 像素。右側雖在陰影中，仍可辨窗間砂米牆的色族，並以轉角的受光長面作參照；無精密色票，無法確認確切材料或拍攝日期，非 2026 年現況紀錄。
- 只改模型外向 +X 的整個原共面牆域（x=66 mm，y=-28～44 mm，實際 z=3～102 mm），扣除四個原凹槽開口後為 3,000 mm²。模型四列為連續沉槽，並非實拍各扇窗的一一對應。不補凹槽背面、揭面、玻璃代理、凸出橫檻，未見背側不延伸。
- 保留原 STL、原 Blender 場景及三張代表圖；新版 Blender、3MF 與兩張補色前對照圖保留於子目錄，不覆寫原圖。來源照片不隨包、不作紋理。
- 根目錄 [hash-manifest.json](hash-manifest.json) 核對既有包檔案與本 README，新版子目錄的 [SHA256SUMS](side-color-20261120/SHA256SUMS) 核對新版交付。另見 [色域](side-color-20261120/domain.json)、[場景與交換驗證](side-color-20261120/verification.json)、[完整幾何驗證](side-color-20261120/whole-geometry-QA.json) 與 [原版重建／視覺核對](https://github.com/hplin50643/taiwan-buildings-3d/blob/d984e8957e84f608037709ba9887686bd6ff8522/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%90%AC%E8%83%BD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/vnu-management-g/side-color-20261120/reproduction-QA.json)。
- 根目錄可執行 `python side-color-20261120/rebuild_exchange.py` 重建 3MF；`blender -b scene.blend -t 2 -P side-color-20261120/apply_side_color.py` 重建新版場景；原補色前後對照的 `--qa-renders` 模式請在暫存副本執行。原場景的未指派材質 `Material` 在新版僅啟用保留旗標，沒有指派至新面；相機、燈光、世界與原材保留。原薄特徵限制仍適用，未實體列印或正式切片。

### 驗證現行預覽

在模型目錄執行 `python display/verify_preview.py`（需 Pillow）。若需獨立比對，先用 Blender 4.3.2 執行 `blender -b side-color-20261120/scene.blend -t 2 -P display/render_current_preview.py -- /tmp/vnu-management-g-preview`，再執行 `python display/verify_preview.py --render-dir /tmp/vnu-management-g-preview`。這會用暫存重繪核對 WebP 的完整 RGBA 像素，不需要原 PNG。

## 證據及近似
- 五層水平窗排、偏左中央玻璃直向區
- 左下跨兩層深凹入口與可見水平梁
- 右側凹窗豎向分格
- 平屋頂、長方量體與低入口雨庇

v2保留左下兩層深凹口與橫梁；凹深依照片近似。右側立面在實拍可見，依其凹窗節奏建模；入口雨庇尺寸近似，後側無清楚影像，未虛構背窗。 官方實拍只有190×143像素，沒有放大新增細節；細窗、柱、深度及間距均為視覺近似，不能作精確復原。現行總務處校圖仍標此館，未取得照片拍攝年代。側後遮擋明示簡化。省略招牌文字、空調、植栽、細欄杆。

## 比例與重建
- 含底板尺寸：150.00 × 108.00 × 105.00 mm，單件最長150mm，各件獨立比例。
- 安裝 requirements.txt；執行 python build_model.py 重建STL，再用 blender -b -t 2 -P render_preview.py 產生可編輯完整網格scene.blend與實際STL圖。
- 執行 validate_model.py、check_layers.py、check_thin_features.py 複核。

## 原幾何檢查及列印限制
- 原STL法向/邊與頂點流形、正體積、單一連通外表面、無分離內腔殼、重建SHA與Blend/STL三角幾何一致：全部通過。
- 0.2mm間距非共面微偏移截面525層，每個閉環及組合Polygon有效性assert全通過，未自動修補無效形狀。
- 0.8mm XY開運算（1mm抽樣）1層超過1%面積損失，最大2.30%。最高層105mm前兩根附牆豎框高於屋簷約1mm，2×3mm實心端部之角隅開運算損失；非0.8mm以下孤立柱，保留粗框。
- 窗頂、拱口、柱廊、雨庇可能需支撐；此篩查不是完整壁厚測量、正式切片或實體試印，支撐不能補救噴嘴解析度。請在切片器複查材料、橋接及支撐可移除性。

## 公開來源
- https://www.vnu.edu.tw/campus
- https://www.vnu.edu.tw/images/campus/map23.png
- https://www.vnu.edu.tw/school_tour.html
- https://administration.vnu.edu.tw/oga/3130
- https://resource.vnu.edu.tw/images/webmap/webmap.jpg

第三方照片及校圖不隨公開模型包重製。
