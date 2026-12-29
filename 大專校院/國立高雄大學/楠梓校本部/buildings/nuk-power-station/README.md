# 國立高雄大學總配電站：歷史照片有界外觀近似

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%">

主視角

</th>
<th width="33.33%">

已見長立面

</th>
<th width="33.33%">

已見短端面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/bea12c5e0d7ca0fbfe745686.webp" alt="主視角" width="240">](previews/front.webp)<br>主視角

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/2a274cb48b682bb952f81406.webp" alt="已見長立面" width="240">](previews/front_elevation.webp)<br>已見長立面

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/f30b9d1e811ee16dcc2c25b2.webp" alt="已見短端面" width="240">](previews/observed_short_end.webp)<br>已見短端面

</td>
</tr>
<tr>
<td width="33.33%">

中性未復原背面

</td>
<td width="33.33%">

屋頂

</td>
<td width="33.33%">

已見立面細節

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/e677c41671114c05842ce150.webp" alt="中性未復原背面" width="240">](previews/rear_unreconstructed.webp)<br>中性未復原背面

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/51b356613aa191d296fe22e0.webp" alt="屋頂" width="240">](previews/top.webp)<br>屋頂

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/36ca3c3b0ed0d9023ce1aa71.webp" alt="已見立面細節" width="240">](previews/front_detail.webp)<br>已見立面細節

</td>
</tr>
</tbody>
</table>

這是可審視的外觀模型，不是全棟精確還原、竣工測繪或 2026 年現況模型。未見背面與另一短端面採中性封閉；不能把空白牆當成實景確認。

## 已完成
- STL、六色基礎材質 3MF、Blender 原始檔、可重建 Python 程式、六張實際模型預覽。
- 已見長立面採四組三窗及下方凹槽／百葉；保守取照片可見節奏，不宣稱完整立面的總窗數已證實。
- 短端面採照片可見兩組雙聯上窗；本機左右端映射屬示意，不能視作方位定位已證明。
- 平屋頂輪廓由官方 NLSC 航照交叉核對；設備、天線、風車、樹木、地下室及內部電力設備不復原。

## 尺寸與限制
- 本機外牆約 31 × 13.5 m、最高女兒牆約 11.38 m，全部為航照／照片比例估計，非建築圖面或現場量測。
- 模型以每估計公尺 5.5 mm 縮放，含展示底座約 192.5 × 96.25 × 65.62 mm。
- 歷史官照未標拍攝日期；NLSC 圖層有 2024 浮水印，但不能據此認定實際拍攝日期。兩者不是同一次現況調查。
- 未知背面與另一短端的門窗、已見短端下方被遮住的百葉位置、完整窗總數仍未確定。沒有把缺口鏡射補造。
- 未實體試印／切片；凹槽、百葉與細線為展示比例簡化，不作最小壁厚或列印成功保證。主體為實心外觀殼；隱藏的 editable 部件為重疊建構件，不是可單獨列印的分件包。
- 3MF 已做 core XML 與數值核對，沒有宣稱 lib3mf 全規格驗證。

六張 1200 × 800 預覽均為無損 WebP，保留原 PNG 的完整 RGBA 像素。使用 Blender 4.3.2 與 Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py` 可從交付網格在暫存目錄重繪；工具核對像素與現行 WebP SHA-256，不覆蓋交付場景。可加 `--scene-output /path/outside/package/scene.blend` 另存重建場景，或用 `--rendered-png-dir /path/outside/package` 另存重繪 PNG；其時間欄位可能不同。精確原始位元請取[轉換前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/bff881da942d3051f97dab980feb69d9f60087fd/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-power-station)；先前已遷移的 PNG 仍見 [原立面細節 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/be26abf395473d67bac022c24552ce3191b18927/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-power-station/previews/front_detail.png) · [原中性背面 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/be26abf395473d67bac022c24552ce3191b18927/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-power-station/previews/rear_unreconstructed.png) · [原屋頂 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/be26abf395473d67bac022c24552ce3191b18927/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-power-station/previews/top.png)。

[原發布逐檔清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/be26abf395473d67bac022c24552ce3191b18927/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-power-station/manifest.json)保留於原提交；本目錄的校驗表與清單對應目前展示檔。

## 檔案
[STL](model.stl) · [3MF](model.3mf) · [Blender](scene.blend) · [來源](SOURCES.md) · [QA](QA.json)


重建：使用 numpy、trimesh、manifold3d 執行 build_model.py，再以 `python export_display_webp.py` 重繪預覽；幾何核驗執行 validate_model.py，Blender 重開核驗執行 verify_scene.py。
