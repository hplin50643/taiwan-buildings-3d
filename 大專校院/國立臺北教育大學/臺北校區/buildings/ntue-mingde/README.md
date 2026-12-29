# 北教明德｜短端屋沿局部中灰

**混基座牆、樹遮長面與未知域未完成分色。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。僅兩個原面局部補色，非全棟完成。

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

[<img src="../../../../../docs/display/catalog/d1d227ebc522e6c306d169c9-640.webp" alt="總覽" width="240">](display/full/preview.webp)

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

[<img src="display/entry-detail-640.webp" alt="短端屋沿" width="240">](display/full/entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="原短端與長面" width="240">](display/full/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="原平屋頂" width="240">](display/full/roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

縮圖為現行補色模型的 WebP；點圖可看同角度的原尺寸無損 WebP。[歷史 PNG、圖像與重繪查核](CHECKSUM-SCOPE.md)。

## 材色範圍
同 `ntue-mingde` 原項目，same-item、count_delta=0。**2150原三角面、STL與build_model.py字節不變**，不切面或加隱蔽窗。原公開包沒有OBJ，不因code會輸出而假稱保留。
- 僅短端屋外沿完整垂直面 x−71、y−16..16、z34..35.6，兩原面名義中灰。全三頂點須符合有限plane與界限，不用中心點／normal門檻。
- 552共面連通域均一，0撤色。其餘2148中性：全高短長牆混上粉磚與下灰基座、凸條跨基座／樹遮段、長屋沿／遠端、屋頂／底、入口雨庇／階、窗背反光框與地面。
- 2022防水記事不證換屋形或屋色，不改原平屋面。保原三層長窄近似、3+2錯列圓窗與另一長面單一低圓窗，不新增遮蔽窗。
- 色／中性邊界是來源範圍，不是真實材接縫；不以補色背書原比例與開口為精測。

## 來源／日期與權利
只親看校方PDF物理頁22兩張建築外觀，不使用內部平面或安全資料。拍攝日期未知；2023-10-25文件日期不是拍攝日，不聲稱2026現況。
原照／PDF私人保存，不公開、不貼圖；未確認CC或再散布授權，不保證商用。HEX僅名義中灰族，不是校準色票。正式GO覆蓋先期review-only文字，但不免除builder QA。

## 格式與列印
[原STL](model.stl) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend)
原150×53mm展示底座，照片近似非實測比例。STL無色；3MF／Blender有真逐面材。兩材標籤不是驗證兩色／四色耗材切片，**未實際列印**，無切片路徑。

## 重建與 QA
原 `build_model.py` → `colorize_model.py` → `export_appearance.py` → `validate_color.py`；Blender `render_color.py`／`verify_color_scene.py`。
完整隔離原build＋color重建、原bytes／全三角multiset、閉合正體積、3MF面材、scene重開、十圖1200×900及圖文hash核對。程序不代替人工來源核對。
原README／previews／validation／render保留歷程，不冒充新QA；舊原尺寸展示 PNG 固定封存，不再重複放在現行模型目錄。

## English scope
Partial only:2 complete short end vertical roof fascia faces mediumgray;2148 otherfacesneutral. Original2150 triangles unchanged;no originalOBJ. Captureunknown;2023documentdate notcamera date.2022waterproofingnote does not establish roofshape/color changes. Original narrow three-storey approximation and staggered circularwindows retained. Not testprinted or validatedfilament slicing.


## 版本 2 名稱勘誤

3MF 與 Blender 物件顯示名稱統一更正為「NTUE Mingde partial color」，並同步匯出、渲染與驗證程式的名稱。場景重新開啟與保存後，除物件名稱及非渲染執行期記錄外，網格、材質、變換、相機、燈光與字幕語義完全相同；場景檔案雜湊因此更新。原 STL、材色陣列與十張預覽位元不變，未重新渲染。原有局部補色及未試印限制不變。

[版本 2 名稱勘誤與當時檔案](https://github.com/hplin50643/taiwan-buildings-3d/blob/6f711e6f81736e5c677c053b078a4134c915db37/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-mingde/VERSION-2-OBJECT-NAME-ERRATUM.json) · [轉換前原始 README](https://github.com/hplin50643/taiwan-buildings-3d/blob/c685c6a5577c93f3262cf50c8a8b0aa35256565f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-mingde/README.md)。勘誤記錄是當時的快照；現行檔案以[現行校驗表](SHA256SUMS)核對。
