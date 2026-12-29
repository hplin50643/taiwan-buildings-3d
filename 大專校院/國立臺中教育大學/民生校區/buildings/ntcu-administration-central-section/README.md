# 中教行政中央入口段｜山牆斜壓頂局部石灰

**混磚柱、拱框與牆窗等材域未完成分色。** partial_color_incomplete=true、fully_colored_exterior=false。僅原斜壓頂完整前域4面名義石灰，非全棟完整補色。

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

[<img src="../../../../../docs/display/catalog/1763411524444b606e57d873-640.webp" alt="總覽" width="240">](full-res/preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="背側" width="240">](full-res/rear.webp)

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](full-res/front.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](full-res/back.webp)

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](full-res/west.webp)

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](full-res/east.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂面" width="240">](full-res/top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="斜壓頂前域" width="240">](full-res/entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="壓頂與拱框" width="240">](full-res/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="斜壓頂頂底中性" width="240">](full-res/roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>


表格使用 640 px WebP 縮圖；點圖可開啟 1200×900 無損 WebP。這 10 張來自同一版模型，與[轉換前 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/6632f66b11b993e5dace92c6b9a3fe931148318a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E4%B8%AD%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/ntcu-administration-central-section/README.md)解碼後的 RGBA 像素逐一相同。原本的無文字及交付 QA 保留為 PNG 版歷史紀錄。現行圖檔校驗見 [SHA256SUMS](SHA256SUMS) 與 [DISPLAY-WEBP-QA.json](DISPLAY-WEBP-QA.json)；原始 PNG 校驗見[封存清單](qa-archive/SHA256SUMS.pre-webp.txt)。

## 材色範圍
同 ntcu-administration-central-section 原項目，same-item、count_delta=0。國立臺中教育大學民生校區行政樓中央入口片段，非全U形樓。7136原三角、STL、build_model.py與原model.obj字節不變。原OBJ確實存在250544bytes，依immutable逐hash保留，不是本次生成；早期無OBJ口述已更正，私有更正歷程保留。
- 全y−25無限plane共10面，先依共享邊BFS分6底座與4獨立斜壓頂。完整4面全納，有限原雙斜臂profile全3點核，沒有bbox裁大面、normal或centroid漏片。
- 其他7132面中性，包括整72面連通拱框及落地豎延伸、混灰黃磚柱、金字和牌匾、窗背反光、主牆與梯。壓頂頂底/回邊與中央山牆亦不染。
- 原模型上平面與後方為片段裁切，不是實體屋皮，不塗屋色。原厚化框與近似幾何保留，色審不背書原精度。中性邊界為證據範圍而非真實材縫。

## 來源與日期
親看官方正面外照，兩完整斜壓頂外緣可分辨，僅名義石灰族非校準色票。官方文化資產身份不證照片年份，不稱2026現況。原照私人不公開、不作紋理，未確認CC或再散布授權，不保證商用。

## 格式與列印
[原STL](model.stl) · [原OBJ](model.obj) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend)
原150mm底座示意比例，非測量比例。實際物件名 NTCU Administration Central Section partial color，依真slug與館名獨立核。STL與原OBJ不冒稱本次彩材；3MF、Blender逐面分材。兩標籤非兩色或四色耗材切片驗證，未實際列印。

## 重建與 QA
原build_model.py → colorize_model.py → export_appearance.py → validate_color.py；Blender render_color.py／verify_color_scene.py。完整隔離Shapely2.1.2精確原build＋color重建，原bytes／全三角multiset、閉合正體積、3MF逐面材、scene重開、十圖1200×900及圖文hash。原README、previews與validation保留歷史，不冒充新QA；原OBJ只讀複製無替換。

## English scope
Partial only:4 complete original sloped gable coping front triangles stone gray;7132 neutral. Whole y-25 plane has10 faces in disconnected6-face support and4-face coping components. Full shared-edge BFS component preserved, all-three-vertex finite original profile verified.72-face arch trim, mixed jambs, walls, window backs and lettering remain neutral. Flat top/rear are section cuts, not roofs. Original7136 triangles and original250544-byte OBJ preserved unchanged, not newly generated. Central entrance section not whole U-shaped building, unknown capture,no2026 survey or tested filament slicing.
