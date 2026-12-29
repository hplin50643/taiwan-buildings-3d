# 國立臺北大學綜合體育館彩色凸窗入口立面段

> **目前色版（2026-11-18 模型）**：本次只改 2 個原三角面的材質；現版共 4,760 面。面數以模型實際指派為準（材質索引／面數：0: pale_concrete = 3,257、1: blue_projecting_bay = 142、2: red_entry_frame = 42、3: yellow_projecting_bay = 36、4: opaque_glazing = 467、5: silver_mullions = 590、6: display_cut_base = 226）。舊統計及舊 QA 為前版歷史，不能作為現版驗證。現版檔案核對請用 [PUBLIC-MODEL-SHA256SUMS](PUBLIC-MODEL-SHA256SUMS)。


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

[<img src="../../../../../docs/display/table-thumbnails/5723c9e832c3920c5fa6597f.webp" alt="入口立面" width="240">](display/front-current.webp?raw=true)<br>入口立面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ac237d24a21e67d7ebaa39e7.webp" alt="正立面" width="240">](display/elevation-current.webp?raw=true)<br>正立面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b1d74367974ea0cfc677cf87.webp" alt="右斜視" width="240">](display/right_oblique-current.webp?raw=true)<br>右斜視

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fe9429c0a561d053ac80700f.webp" alt="俯視" width="240">](display/top-current.webp?raw=true)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/18d86ae3c7edd5e4adbe71fc.webp" alt="任意展示背切面" width="240">](display/rear-current.webp?raw=true)<br>任意展示背切面

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可開啟同角度全尺寸無失真 WebP；本頁展示不變更模型或材質。

三峽校區的 **新建模立面薄切段**，不是完整體育館／四棟量體。依 2019 建築師作品攝影與校方低角度實景，保留藍色深凸窗、紅色低入口框、黃色窄凸窗、左三層凹陽台、右上穿空梁與底層凹入玻璃廊。


## 下載與編輯
- `model.3mf`：7 個逐面可編輯材質；非多噴頭／AMS 配置。
- `scene.blend`：與 STL 相同三角網格；材質可直接編輯。
- `model.stl`：單一連通、封閉的單色幾何。
- `build_model.py`、`render_model.py`：可重建幾何、材質與五張實際網格預覽。

展示尺寸 **198 × 30 × 50.2 mm**；照片比例近似，非實測比例或 BIM。背面及端部是任意平整展示切面，不能當作真實建築後立面／平面。未建模不可見屋頂、地下層、其餘四棟量體、坡道、樹木、人物、招牌。玻璃為不透明凹入面；窗櫺、層高與欄杆有列印尺度簡化。官方 2025-12-15 是發布日期，不代表照片拍攝日期。

## 製造限制
原始 STL 拓撲、252 層截面和所有整體分量 0.8 mm 侵蝕通過；**這不表示細節皆可列印**。獨立局部侵蝕實測顯示 0.75 mm 藍窗窗櫺會消失；其他細窗、欄杆也可能因噴嘴與縮放合併。凸窗底、陽台、穿空梁有懸挑／橋接，須自行切片判斷支撐與方向。沒有實體試印、FFF 切片、強度認證。

## 重建
Python 3.12，見 `requirements.txt`；`python build_model.py`；`python qa_model.py --out .`；`python check_features.py`；`python verify_exchange.py`（需 lib3mf）；`blender -b -t 4 --python render_model.py`；`blender -b --python verify_scene.py`。

[展示轉檔與來源核對](display/thumbnail-proof.json) · [展示檔 SHA-256](display/SHA256SUMS)。

資料來源與限制見 [SOURCES.md](SOURCES.md)、[QA.md](QA.md)。參考照片不在套件內；此套件只授權自行產生的模型／程式，不授權原建築或第三方照片。


## 2026-11-18 藍框右側尾端有限補色

本輪僅原3825/3827兩面0→1，補齊x79完整8面藍側框，其餘4758面與幾何不變。詳見 [BLUE-RETURN-CONTINUITY.md](BLUE-RETURN-CONTINUITY.md) 的來源、名義深度與歷史HOLD改判界線。新版可重建入口 `rebuild_blue_return.py` 及 `rebuild-baseline/`；原build_model.py保持歷史版，單獨重跑會回復本輪舊色。7材與原5張1200×1200構圖保持；模型發布當時的檔案雜湊見[原色版發布清冊](https://github.com/hplin50643/taiwan-buildings-3d/blob/d71dd71b155a10f657d0c411033b75b68826221b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%A4%A7%E5%AD%B8/%E4%B8%89%E5%B3%BD%E6%A0%A1%E5%8D%80/buildings/ntpu-gym-colored-bay-entry-facade-segment/MANIFEST.json)及[發布時的色版校驗](https://github.com/hplin50643/taiwan-buildings-3d/blob/d71dd71b155a10f657d0c411033b75b68826221b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%A4%A7%E5%AD%B8/%E4%B8%89%E5%B3%BD%E6%A0%A1%E5%8D%80/buildings/ntpu-gym-colored-bay-entry-facade-segment/PUBLIC-MODEL-SHA256SUMS)。更早的單色資料仍可於[固定歷史版本校驗](https://github.com/hplin50643/taiwan-buildings-3d/blob/48588274dfb149bab982be14d5cb4d0107ed86fe/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%A4%A7%E5%AD%B8/%E4%B8%89%E5%B3%BD%E6%A0%A1%E5%8D%80/buildings/ntpu-gym-colored-bay-entry-facade-segment/SHA256SUMS)追溯。
