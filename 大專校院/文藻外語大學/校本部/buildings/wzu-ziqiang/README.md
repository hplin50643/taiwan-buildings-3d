# 文藻自強樓｜欄板與階梯局部材色示意

**屋頂、混材柱牆與未知面未完成分色。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。只保有據欄板／樓板邊／階梯外面，並非全館完成。

## 模型預覽

以下十張為現行局部材色模型的渲染圖。點圖可開啟 1200 × 900 無失真 WebP，與已校驗的 PNG 解碼像素完全一致。 [現行校驗與歷史版本](CHECKSUM-SCOPE.md) · [檔案 SHA-256](SHA256SUMS) · [全尺寸逐張證據](display/lossless-proof.json)。

<table width="100%">
<thead>
<tr>
<th width="33.33%">

總覽

</th>
<th width="33.33%">

背側

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/6108fecf909f93bd1b84b6ef-640.webp" alt="總覽" width="240">](display/full/preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="背側" width="240">](display/full/rear.webp)

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](display/full/front.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](display/full/back.webp)

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](display/full/west.webp)

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](display/full/east.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂面" width="240">](display/full/top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="入口" width="240">](display/full/entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="前欄板" width="240">](display/full/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="屋部" width="240">](display/full/roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

## 材色範圍
同 `wzu-ziqiang` 原項目，same-item、count_delta=0。原1928三角面及STL/build_model.py字節完全保留，無切面／新增幾何。原公開包沒有OBJ，隔離重建產出的OBJ不冒稱原件。
- 原前欄板492面、樓板真正前fascia8面、入口階踏立面24面、左梯外側斜欄牆完整域2面，總526面近似暖灰。
- 48個初候選面與未知表面共面連通，因此整域撤為中性；左斜梯候選不能任切長面染滿。未新增孔洞／修正原粗梯形。
- 其餘1402面中性：全hip屋頂、全高柱、主牆、窗背與反光簾、設備、側後及未證梯底。低角度綠屋邊不能證明整坡綠，未移植別棟屋色。
- 兩照片窗下板紅／藍色不同但拍攝日未定，原無板／牆細分界，所以不任選新版、不以三角面畫色塊。
- 色與中性邊界只表示證據與拓撲限制，不代表真實材接縫。原近似幾何不因補色背書，未新增文字／樹木／人物或鄰樓。

## 日期／權利
校方外觀照與官方PDF實頁79／印刷2-73；2023-12填表、2025-03-12文件版次不是照片拍攝日，不稱某年現況精測。只讀外觀，不取防災內部配置。
原照片/PDF私人保存、不公開、不作貼圖；未確認CC或再散布授權，不保證商用。HEX只是展示色族，非校準色票。

## 格式與列印
[原STL](model.stl) · [材色3MF](appearance.3mf) · [Blender](scene.blend) · [原說明](ORIGINAL-MONOCHROME-README.md)
原150×94mm展示底座非精測比例。3MF基本面材與Blender逐面材質，STL本身不含色。兩材質標籤不是已驗證兩色／四色耗材切片專案；**未實際列印**，未提供切片路徑，原薄欄與梯風險不因補色解除。

## 重建與 QA
原 `build_model.py` → `colorize_model.py` → `export_appearance.py` → `validate_color.py`，Blender執行 `render_color.py` 與 `verify_color_scene.py`。
逐三角座標、原字節、閉合正體積、3MF面材、完整隔離重建、scene重新開啟、十圖及圖文hash檢核。整個共面連通域同材另驗，程式不取代人工來源判讀。
原單色previews/renderer/validation保存為歷程，不當新材色QA；未刪除原檔。

[原發布版 README 與當時的校驗紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/49cb250f7170d5b4705fa71c5cbefec2eda686d7/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-ziqiang/README.md)。

[舊版繁中 README 原文（固定歷史版本）](https://github.com/hplin50643/taiwan-buildings-3d/blob/c4c35213ee9702bdb7bd943aa4246103f71ea8a2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-ziqiang/README.zh-TW.md)。
