# 虎尾校門與警衛室｜弧雨庇外緣局部淡藍綠

**含字曲牆、玻璃與其餘域尚未完成分色。** partial_color_incomplete=true、fully_colored_exterior=false。僅弧雨庇外側立邊128面名義淡藍綠，非整校門全色。

## 模型預覽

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

[<img src="../../../../../docs/display/table-thumbnails/3904bfee9edc10564a0cbf3b.webp" alt="總覽" width="240">](<preview.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/837b91f71201fa5a9d34cdf4.webp" alt="背側" width="240">](<rear.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/b26baa0cae5ce5bdcdaedf92.webp" alt="正面" width="240">](<front.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/40289d2c033c56109c952072.webp" alt="背面" width="240">](<back.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/ed89c8869a983b2f16a7076c.webp" alt="西側" width="240">](<west.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/739ec8e772d6992144cc65ef.webp" alt="東側" width="240">](<east.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/8a481aedd3b71de96e339ad8.webp" alt="頂面" width="240">](<top.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/c024b91a9039b84c82cdac1d.webp" alt="完整雨庇" width="240">](<entry-detail.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/2aeb84499f876561a4d67d70.webp" alt="左外緣" width="240">](<facade-detail.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/9be6c2f0e6632647c306bef0.webp" alt="右外緣" width="240">](<roof-detail.webp>)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>


## 材色範圍
同 nfu-main-gate 原項目，same-item、count_delta=0。國立虎尾科技大學校本部（第一教學區）既有校門與警衛室，非全廣場。原1720三角及STL/build_model.py字節不變，20原件無OBJ。
- 原curved_wall外半徑83，中心(48,67)、254..286度、z19..21.7，64真chord各完整2面共128。全3頂點plane/tangent/z界1e-5核，每無限plane恰等有限域，保原Boolean三角，不用normal閾漏片。
- 其餘1592面中性：含黃字校名兩牆無文字材界、雨庇上皮/內背/端/底、框玻璃反光混窗、警衛室屋背/設備/階地。淡藍綠為不透明名義示意，不新造透明板、窗框或字樣。
- 原未有虎雕仍不造2025虎雕，鄰教學大樓/另景觀不納。補色不追認原近似幾何，證據邊界非真材縫。

## 來源與日期
親看官方位置PDF第2頁校門近照及空拍；抽圖為同PDF證據非獨立新源。不使用QR目標。文檔2025-06-27非已驗拍攝日，不稱2026現況。原照私人保存、不公開、不作紋理、不建人物；未確認CC或再散布授權，不保證商用。

## 格式與列印
[原STL](model.stl) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend)
150mm底座為原示意尺寸非測量比例。物件明名 NFU Main Gate partial color，獨立核真slug/館名。STL無色，3MF/Blender逐面分材，不是兩色或四色耗材切片驗證，未實際列印。

## 重建與 QA
原build_model.py → colorize_model.py → export_appearance.py → validate_color.py；Blender render_color.py／verify_color_scene.py。完整隔離Shapely2.1.2精確原build＋color重建、原bytes/全三角multiset、共面均一、閉合正體積、3MF面材、scene重開、十圖1200×900與hash。原README/previews/validation保留歷史，不冒新QA，不刪檔。

## English scope
Partial only:128 original outer curved canopy fascia triangles pale muted blue-green;1592 neutral. Exact64 finite chord facets centered48,67 radius83 angles254..286 z19..21.7,all3vertex whole planes equal finite domains. Canopy top/inner/ends/underside, lettered walls, mixed glass and guardhouse rear neutral. Original1720 triangles and20 immutable files unchanged;no originalOBJ. OfficialPDF2025-06-27 publication not imagecapture;not2026. No tiger sculpture, adjacent teaching tower, transparency or geometrychanges; sameitem/count0/no filament test.

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%99%8E%E5%B0%BE%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8%EF%BC%88%E7%AC%AC%E4%B8%80%E6%95%99%E5%AD%B8%E5%8D%80%EF%BC%89/buildings/nfu-main-gate/README.md)。
