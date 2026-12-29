# 萬能科技大學萬強館（舊圖碼 PH008）

**本次僅補右端前角與中央兩柱的朝外窄面。** 4 個原三角使用未校準暗灰綠代理 `#536C62`；遠端受樹木遮擋的第三柱及其餘面不改，共 1,000 面維持原暖中性展示色。不是全棟彩色；原 STL 與全部 1,004 三角不變。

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

[<img src="../../../../../docs/display/table-thumbnails/d4c59f37f4412e015fd16d55.webp" alt="萬強館右側總覽" width="240">](display/right-overview.webp)<br>右側總覽，含完整底座

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/98ba7f319633ef26fa80e5b1.webp" alt="萬強館右端柱細節" width="240">](display/right-wall-detail.webp)<br>右端柱細節，遠端柱維持原色

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

兩張預覽均由上方連結的現行 Blender 補色場景重繪。點圖可開啟 1000 × 800 無損 WebP，其像素與原補色後驗證圖完全相同。[渲染核對](display/render-proof.json)記錄來源與校驗。[展示圖 SHA256](display/SHA256SUMS) 可核對 WebP。原中性代表圖與補色前對照不在此處重複展示。兩張補色後原 PNG 可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/ca6e3ba068677c1f3a98b2c6c269230122d9e57c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%90%AC%E8%83%BD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/vnu-wanqiang-ph008/side-color-20261120/SHA256SUMS)核對，現行版改以無損 WebP 校驗。

## 本次上色範圍與限制

- [萬能科大官方校景第 45 張](https://www.vnu.edu.tw/images/campus/map45.png) 僅 190×143 像素。右端與長面轉角的柱，及右端中央柱，在可見處呈暗灰綠。色值只是近似色族，不是材料種類、實測色票或 2026 年現況。拍攝日期未知。
- 只改模型 x=+67.2 mm、法向 +X、y 中心在 −24 與 5 mm 的兩個完整原矩形，實際 z=3～49 mm（柱體原延伸至 50 mm，屋簷自 49 mm 遮合），總面積約 202.4 mm²。兩柱返面與背面、窗凹、牆、橫構件、屋頂及正面均不延伸上色。
- 第三柱 y 中心為 34 mm，照片遠端與樹幹、枝葉交疊，不足以確認暗色直線屬於同柱或完整柱面，因此保留其兩個候選面中性。來源照片不隨包，不作紋理。
- 原 STL、原 Blender 場景及三張代表圖保留。新版場景、3MF 與兩張補色前對照圖保留在子目錄，不覆寫原模型。根目錄 [hash-manifest.json](hash-manifest.json) 核對既有檔案與本 README；新版 [SHA256SUMS](side-color-20261120/SHA256SUMS) 核對新版交付。另見 [限定色域與未上色候選](side-color-20261120/domain.json)、[場景與交換驗證](side-color-20261120/verification.json)、[完整幾何驗證](side-color-20261120/whole-geometry-QA.json) 與 [原版重建／視覺核對](https://github.com/hplin50643/taiwan-buildings-3d/blob/ca6e3ba068677c1f3a98b2c6c269230122d9e57c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%90%AC%E8%83%BD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/vnu-wanqiang-ph008/side-color-20261120/reproduction-QA.json)。
- 可從根目錄執行 `python side-color-20261120/rebuild_exchange.py` 重建 3MF，以及 `blender -b scene.blend -t 2 -P side-color-20261120/apply_side_color.py` 重建新版場景。原先補色前後對照的 `--qa-renders` 模式請在暫存副本執行。原未指派材質 `Material` 在新版僅啟用保留旗標，沒有指派至新面；相機、燈光、世界與原材保留。原薄特徵限制仍適用，未正式切片或試印。

### 驗證現行預覽

在模型目錄執行 `python display/verify_preview.py`（需 Pillow）。若需獨立比對，先用 Blender 4.3.2 執行 `blender -b side-color-20261120/scene.blend -t 2 -P display/render_current_preview.py -- /tmp/vnu-ph008-preview`，再執行 `python display/verify_preview.py --render-dir /tmp/vnu-ph008-preview`。這會用暫存重繪驗證 WebP 的完整 RGBA 像素，不需要原 PNG。

## 證據及近似
- 兩層低館、沿長軸的雙坡屋頂
- 長邊深色構架、分格成對窗
- 端牆窗與橫梁

官網校景仍有萬強館名稱；PH008見2024官方交通PDF，現行校圖未獨立標此號，故不視為當年完整現況保證。實拍受樹遮擋，窗數和深度僅大輪廓近似。 官方實拍只有190×143像素，沒有放大新增細節；細窗、柱、深度及間距均為視覺近似，不能作精確復原。現行總務處校圖仍標此館，未取得照片拍攝年代。側後遮擋明示簡化。省略招牌文字、空調、植栽、細欄杆。

## 比例與重建
- 含底板尺寸：150.00 × 93.00 × 61.00 mm，單件最長150mm，各件獨立比例。
- 安裝 requirements.txt；執行 python build_model.py 重建STL，再用 blender -b -t 2 -P render_preview.py 產生可編輯完整網格scene.blend與實際STL圖。
- 執行 validate_model.py、check_layers.py、check_thin_features.py 複核。

## 原幾何檢查及列印限制
- 原STL法向/邊與頂點流形、正體積、單一連通外表面、無分離內腔殼、重建SHA與Blend/STL三角幾何一致：全部通過。
- 0.2mm間距非共面微偏移截面305層，每個閉環及組合Polygon有效性assert全通過，未自動修補無效形狀。
- 0.8mm XY開運算（1mm抽樣）0層超過1%面積損失，最大0.02%。窗框與框架為附牆裝飾，至少1.1mm；坡屋頂末端薄截面屬連續屋脊尖端，不是孤立承重柱。沒有用支撐宣稱修復薄特徵。
- 窗頂、拱口、柱廊、雨庇可能需支撐；此篩查不是完整壁厚測量、正式切片或實體試印，支撐不能補救噴嘴解析度。請在切片器複查材料、橋接及支撐可移除性。

## 公開來源
- https://www.vnu.edu.tw/campus
- https://www.vnu.edu.tw/images/campus/map45.png
- https://www.vnu.edu.tw/school_tour.html
- https://administration.vnu.edu.tw/oga/3130
- https://resource.vnu.edu.tw/images/webmap/webmap.jpg
- https://www.vnu.edu.tw/file_32651_萬能科大交通資訊.pdf

第三方照片及校圖不隨公開模型包重製。
