# 北教行政圖書單群｜兩正面屋外沿局部灰

**磚牆、入口及窗背未完成分色。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。行政與圖書兩命名館保留原同一連通院落群、同一slug，不拆套。

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center"></th>
<th width="33.33%" align="center"></th>
<th width="33.33%" align="center"></th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/display/preview-640.webp" alt="總覽" width="240">](appearance/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/rear-640.webp" alt="背側" width="240">](appearance/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/front-640.webp" alt="正面" width="240">](appearance/front.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

總覽

</td>
<td width="33.33%" align="center">

背側

</td>
<td width="33.33%" align="center">

正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/display/back-640.webp" alt="背面" width="240">](appearance/back.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/west-640.webp" alt="西側" width="240">](appearance/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/east-640.webp" alt="東側" width="240">](appearance/east.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背面

</td>
<td width="33.33%" align="center">

西側

</td>
<td width="33.33%" align="center">

東側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/display/top-640.webp" alt="頂面" width="240">](appearance/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/entry-detail-640.webp" alt="行政屋外沿" width="240">](appearance/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/display/facade-detail-640.webp" alt="圖書屋外沿" width="240">](appearance/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

行政屋外沿

</td>
<td width="33.33%" align="center">

圖書屋外沿

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/display/roof-detail-640.webp" alt="原院落與屋邊" width="240">](appearance/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

原院落與屋邊

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>


點圖可查看無失真的全尺寸 WebP。[現行圖檔與校驗說明](CHECKSUM-SCOPE.md)。

## 材色範圍
同 `ntue-admin-library-complex` 原項目，same-item、count_delta=0。**6092原三角面、STL與build_model.py字節不變**，不切面或造金字；原公開包無OBJ，不因原code會輸出而假稱保留。
- 只兩個完整屋頂外沿垂直矩形：y−65.8及y+65.8、x−65.5..65.5、z71.2..72.7，2＋2＝4原面中灰。
- 每三角全部頂點須符合原有限plane與界限，不採中心點／normal門檻。全1625共面連通域均一、0撤色。
- 其餘6088中性：全高混紅磚／灰基座牆、入口上方金字與下灰石跨面、窗背混玻璃／簾／框、窗橫浮條、水平屋頂、內院邊、側return、連翼、階與地面。
- 色／中性邊界是本次證據範圍，不是真實材接縫；不新增材料邊界、不追認原近似量體與開口為實測。院落保留原透空。

## 來源／日期與權利
只親看校方PDF物理頁11／42的四張建築外觀照片，不使用內部平面或安全資訊。拍攝日期未知，2023填表日期不是拍攝日期，不聲稱2026現況。兩正面真屋邊灰族可與原獨立外沿對位。
原照／PDF私存，不公開或貼圖；未確認CC／再散布授權，不保證商用。HEX是名義灰族，不是校準色票。來源GO是有界放行，先期review-only文字非免除builder QA。

## 格式與列印
[原STL](model.stl) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend) · [現行檔案校驗](SHA256SUMS)
原142×150mm展示底座，照片近似非精測比例。STL無色；3MF／Blender真逐面材。兩材標籤不是驗證兩色／四色耗材切片；**未實際列印**，無切片路徑。

## 重建與 QA
原 `build_model.py` → `colorize_model.py` → `export_appearance.py` → `validate_color.py`；Blender `render_color.py`／`verify_color_scene.py`。
完整隔離原build＋color重建、原bytes／三角multiset、閉合正體積、3MF面材、scene重開、十圖1200×900及圖文hash核對；現行展示改採全解析 WebP 像素與檔案校驗；程序不代替人工來源審核。
原單色 previews、工程及驗證資料仍保留；改版前的展示 PNG 和舊 README 見歷史固定連結，不冒充現行 QA。

## English scope
Partial color only:4 existing outward vertical roofedge fasciafaces (2+2) nominalgray. All6088 otherfacesneutral. Two namedadministration/librarybuildings remain ONE originalconnectedgroup andslug. Original6092 triangles unchanged;no originalOBJ. Photo captureunknown;2023formdate notcapturedate. Exteriorphotosonly,no interior/securityreconstruction. Not testprinted or validatedfilament slicing.
