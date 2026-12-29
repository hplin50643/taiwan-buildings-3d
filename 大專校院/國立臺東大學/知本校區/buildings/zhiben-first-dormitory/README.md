# 國立臺東大學知本校區：第一學生宿舍主要棟群

## 模型預覽

點縮圖可看 900 × 800 無損 WebP。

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

[<img src="../../../../../docs/display/table-thumbnails/1ec82a2fbbb57719725d55cf.webp" alt="正斜視" width="240">](display/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/95dd86ab9e116b12c570b7c7.webp" alt="來源角度" width="240">](display/source-angle.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d1c516962fc2faaefcd1f533.webp" alt="立面" width="240">](display/elevation.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

正斜視

</td>
<td width="33.33%" align="center">

來源角度

</td>
<td width="33.33%" align="center">

立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fa23d072ccf93f9d1e42da4a.webp" alt="背向" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0ea390ff364ee1944f487347.webp" alt="左側" width="240">](display/left.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9f8ff3be4f4644c0470d9ac7.webp" alt="右側" width="240">](display/right.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背向

</td>
<td width="33.33%" align="center">

左側

</td>
<td width="33.33%" align="center">

右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1e87170b23dbc394b50c0fda.webp" alt="上視" width="240">](display/top.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

上視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

三列平行五層住宿棟及屋頂小塔；不含所有連接廊、附屬車棚。

公開外觀詮釋模型，非測量或校方官方模型。含底座尺寸：150.00 × 110.00 × 47.70 mm；最長邊150 mm，各件獨立縮尺。-Y為展示正面，不代表地理北向。舊照片不能證明2026年每個細節未變。

### 現行外觀與限制

前側有證灰米牆／淡藍灰樓帶、暗凹廊、紅褐坡面與塔頂磚紅凹板；紅板不是玻璃。後牆、左端牆、後淺窗與主屋頂反側山牆／簷邊是既有構件材料延續推估，不是逐面實照證實；樹遮低層也僅推估。塔身不規則拼貼、端陽台、底座維持原狀。

2026-11-13 交付版只補上三座塔體來源朝向的屋頂端面，15 個原中性三角沿用既有淺灰白；另一端、斜屋面、底腹、紅嵌板與塔身不變。沒有新幾何或材界，亦不宣稱全棟精確配色。

[材料來源與歷史版本界線](APPEARANCE.md) · [彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend) · [原始 STL](model.stl) · [原始中性 Blender](scene.blend) · [現行 SHA-256](PUBLIC-MODEL-SHA256SUMS) · [校驗範圍](CHECKSUM-SCOPE.md)

## 證據與近似
三列五層外廊、端部陽台、小塔與雙坡帽有照片支持。棟間距、深度、屋頂坡度與窗數為近似；遠側與連接廊資料不足而簡化，不重建室內或設備。

來源詳見sources.json。已檢視所列照片像素並交叉核對標題和校區，不以圖片檔名單獨判定身份。原始照片未納入套件。

## 重建與檔案
model.stl為毫米制；scene.blend為可編輯單一網格，含原始程式文字。previews內正、背與立面圖直接從交付STL生成，屬歷史中性幾何證據，不是現行展示圖。

```sh
python -m pip install -r requirements.txt
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python section_check.py
```

現行彩色模型與七視圖另見[彩色重建](APPEARANCE.md#現行驗證與重建)。原程式可獨立離線重建，無須原照片、其他模型或網路。Blender 4.3.2；其餘依賴版本見requirements.txt。

## 列印建議
主要外廊凹處、陽台及塔頂簷需局部支撐；柱最細約1.1 mm。

建議0.12–0.16 mm層高。請自行於切片器檢查支撐、橋接、細節與首層；沒有實體試印或切片器驗證。

## 驗證
validation.json記錄原始二進位STL法線單位長及繞序一致、無退化面、封閉、邊與頂點流形、單一連通表面且無分離內腔殼、正體積、150 mm最大尺寸、乾淨目錄重建SHA256及Blender/STL幾何一致。

本件8688三角面，體積271768.43 mm³。section_validation.json另檢查239個0.2 mm等距幾何截面；這不是切片器、刀路或支撐驗證，也不宣稱窮盡所有可能自交問題。
