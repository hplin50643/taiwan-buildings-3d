# 萬能萬芳樓 V｜主屋帽前緣局部灰棕

**金字牆、側廊與柱窗等材域未完成分色。** partial_color_incomplete=true、fully_colored_exterior=false。只主高樓屋帽前外沿完整2面名義灰棕，非全棟完整補色。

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

[<img src="../../../../../docs/display/table-thumbnails/9fb49cb2d196625473becb02.webp" alt="總覽" width="240">](<preview.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/c9ec22f7ab2fb00138c88bef.webp" alt="背側" width="240">](<rear.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/7eb6a76b7b14eef3d9d6696e.webp" alt="正面" width="240">](<front.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/67753a49601e8c38c060e975.webp" alt="背面" width="240">](<back.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/3556695c79cf236b39d9c7ad.webp" alt="西側" width="240">](<west.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/ae4ec0089586f982549583d1.webp" alt="東側" width="240">](<east.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/050be2e8971aa4ed67467f8d.webp" alt="頂面" width="240">](<top.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/fc8beebe4e89d26052d2e325.webp" alt="主帽前緣" width="240">](<entry-detail.webp>)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/42ac7503b025495dcceb21b5.webp" alt="右側未核屋帽" width="240">](<facade-detail.webp>)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/8fc1d5acf649d4df9a1149ad.webp" alt="主屋帽與上皮" width="240">](<roof-detail.webp>)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>


## 材色範圍
同 vnu-wanfang-v 原項目，same-item、count_delta=0。萬能科技大學校本部萬芳樓單群；萬能會館與迎賓用途非另棟，不增套數。3742原三角與STL/build_model.py原bytes不變，17原件無OBJ，不造原件。
- y−21整個無限plane只含2三角，完整矩形x−47..31、z132..134.2全納，未裁掉隱蔽部分，全部3頂點有限域核對，不normal或centroid漏選。
- 其餘3740面中性。右開廊屋帽10個連通三角的照片遠右終點未證，全體不染；同plane另18片凹口並非屋帽。金字主牆、全高柱跨遮蔽基座、窗框反光、左翼、入口與地面均不擴染。
- 主帽頂、底、左右回面及其他屋面未知中性。灰棕不是黑色陰影，HEX是名義族非精確材料。原近似幾何不修正或藉補色追認精度，不新增金字。中性色邊界不代表真實材縫。

## 來源與日期
親看官方190×143照片，洪志傑攝影標記保留於私有原照；只主帽前緣完整可辨。拍攝日未知，不稱2026現況或測繪。原照片私人不公開、不作紋理，未確認CC或再散布授權，不保證商用。

## 格式與列印
[原STL](model.stl) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend)
原150mm底座示意比例非測量比例。實際物件名 VNU Wanfang V partial color，真slug與館名獨立核對。STL無色；3MF、Blender逐面分材。兩材標籤非兩色或四色耗材切片驗證，未實際列印。

## 重建與 QA
原build_model.py → colorize_model.py → export_appearance.py → validate_color.py；Blender render_color.py／verify_color_scene.py。完整隔離Shapely2.1.2精確原build＋color重建、原bytes／全三角multiset、閉合正體積、3MF逐面材、scene重開、十圖1200×900與圖文hash。原README、previews及validation保留歷史不冒充新QA，沒有刪檔。

## English scope
Partial only:2 complete main tower cap front faces muted gray-brown;3740 neutral. Whole y-21 infinite-plane selection equals finite rectangle x-47..31,z132..134.2. Right loggia cap10 connected triangles remain neutral because full photographic termination is not verified. Gold-lettered walls, full-height piers, glazing, roof top/underside/returns, rear and base remain neutral. Original3742 triangles and17 immutable files unchanged,noOBJ. Wanfang hotel/reception associations are one building, not added models. Original190x143 photo nominal family only, unknown capture, not2026 survey. No tested filament slicing.

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%90%AC%E8%83%BD%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/vnu-wanfang-v/README.md)。
