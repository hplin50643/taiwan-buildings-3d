# 國立高雄大學西門行人入口門柱與車阻核心

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

實際模型

</th>
<th width="33.33%" align="center">

實際模型

</th>
<th width="33.33%" align="center">

實際模型

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/catalog/b8ef919f211c18a237c7a643-640.webp" alt="總覽" width="240">](previews/front.webp?raw=true)<br>總覽

</td>
<td width="33.33%" align="center">

[<img src="previews/readme-front_elevation-640.webp" alt="正立面" width="240">](previews/front_elevation.webp?raw=true)<br>正立面

</td>
<td width="33.33%" align="center">

[<img src="previews/readme-campus_side-640.webp" alt="模型背側非實拍證實" width="240">](previews/campus_side.webp?raw=true)<br>模型背側非實拍證實

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="previews/readme-side-640.webp" alt="側面" width="240">](previews/side.webp?raw=true)<br>側面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/6b06def9a95ca5722a8ebd3e.webp" alt="模型頂視" width="240">](previews/top.webp?raw=true)<br>模型頂視

</td>
<td width="33.33%" align="center">

[<img src="previews/readme-barrier_detail-640.webp" alt="車阻近似" width="240">](previews/barrier_detail.webp?raw=true)<br>車阻近似

</td>
</tr>
</tbody>
</table>

其中 5 張改用最長邊 640 像素的 WebP 縮圖。點圖可開啟對應的原尺寸檔；無損 WebP 保留原 PNG 的完整 RGBA 像素。[替換前的預覽目錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/2eea19f8bec17c09e5e8536375716b59ee54bcec/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-west-gate-core/previews)可供核對原檔。

官方歷史照片支持的有界入口構造近似，不是獨立館舍，不含背景綜合第一大樓、整條道路或西門全景。四張照片未標攝影日期，不能當作2026現況。


## 下載
[STL](model.stl) · [七色3MF](model.3mf) · [Blender](scene.blend) · [建模程式](build_model.py) · [SHA256](SHA256SUMS)

## 已見與近似範圍
- 已見左淺灰石柱、右暗色橫柵門柱及白色上帶/石帽，兩柱不對稱。右柱只在已見正面與側面建橫柵，未知背面中性。
- 第3張來源可見左右兩組複合銀色曲管車阻，各有前大弧與後窄高迴轉、低處返彎；不是四個獨立普通U。模型以連續返彎簡化，遮蔽處的連接/落地拓樸未證實，不可當實際管件施工圖。
- 右前一支低矮倒U橫管有黃色套管。模型管徑加粗、彎曲段離散化，未量測。
- 左柱被來源畫面裁切，完整寬度/深度、柱間距、曲管進深、鋪面與整體尺寸皆估計。底座為展示支承；背景自行車架、柵欄、燈柱、樹木及建築不納入。
- 模型含底座尺寸約 90.00×90.00×39.45 mm。非測繪比例認證。

頂視展示圖改用 1200 × 900 無損 WebP，與原 PNG 的 RGBA 像素逐一相同；正面代表圖、模型、場景和既有 QA 證據不變。用 Blender 4.3.2 與 Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py` 可在暫存目錄重建頂視圖，不覆寫 Blender 場景或其他視角。工具會先核對渲染像素的 SHA-256；若需位元完全相同的 PNG，請下載[原始頂視 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/0f2fc1123d622a83ba252b9287f2e9e824c74d69/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-west-gate-core/previews/top.png)，Blender 重渲染的時間和路徑欄位可能不同。

[原發布逐檔清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/0f2fc1123d622a83ba252b9287f2e9e824c74d69/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-west-gate-core/manifest.json)保留於原提交；本目錄的校驗表與清單對應目前展示檔。

## QA與列印限制
單一封閉連通、15346三角面；STL逐三角、核心3MF頂點/三角/面材質及Blender重開另驗。這是檔案與幾何通過，不是完整實景拓樸驗證或實體試印。

未試印，細管/返彎/百葉有斷裂及支撐風險，不保免支撐/全域最小壁厚。3MF含面材質，不保證任何廠切片器會自動分配料槽。隱藏原創預聯集部件便於編輯，不是分件列印成品。

## 重建
以含numpy/trimesh/manifold3d的Python執行build_model.py，再用Blender執行render_model.py；validate_model.py與verify_scene.py核對網格及場景。

[來源](SOURCES.md) · [幾何QA](QA.json) · [外觀QA](visual-review.json)
