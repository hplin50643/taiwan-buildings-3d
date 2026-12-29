# 知本人文廣場側群｜上兩平台左短返有限補色

局部材色仍未完成。原4上平台前面保持，新增4左短返面/2完整連通域，合8配色/4734中性/4742原面。原2palette名稱與色票逐項保持，front歷史名稱不另改；未選材索引、STL、build與工程原件不動，無原OBJ。

本次是原校方4126×2751廣場照再次逐像素檢視，不是新拍照片。只取x55.9、y−42.5..−41、z29..30.2與38..39.2的原外露左立返面，可分辨同外凸前邊灰石族與乳白底梁。原1.2厚/1.5露深平台盒與真欄板/斜牆僅粗對應，不認證精測或整幾何，不跨主柱、斜牆、底、頂、右返、背及下兩層。HEX為名義同構件暖灰族，不是校準漆色；拍攝日未知，非2026現況。

新查校方校園介紹PDF第7至9頁：另側字塔/窗列不對應原後素牆，演藝廳玻璃格雨棚與字燈通風混材不對應原實填弧板，不據此擴色。照片與裁切均私人參考、不公開、不貼圖，未推定再散布或商用權。

原0混材連通域，本次仍0。LANDING-LEFT-RETURN來源QA固定pending-final，最終獨審另檔；較早的 4 面版本另存於歷史校驗，不是現行說明。本次非完整學院、非全模型配色，未試印或驗證兩料切片。

<a name="最新模型預覽"></a>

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

[<img src="../../../../../docs/display/catalog/f76d8e3e7ef9cbada2eda3ee-640.webp" alt="總覽" width="240">](display/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="背側" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)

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

[<img src="display/back-640.webp" alt="背面" width="240">](display/back.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/west-640.webp" alt="西側" width="240">](display/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/east-640.webp" alt="東側" width="240">](display/east.webp)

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

[<img src="display/top-640.webp" alt="頂面" width="240">](display/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="上兩平台" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="廣場側群" width="240">](display/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

上兩平台

</td>
<td width="33.33%" align="center">

廣場側群

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋頂" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

屋頂

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖查看 1200 × 900 無損 WebP。最後三張為局部近照。

## 格式與列印
[原STL](model.stl) · [逐面材色3MF](appearance.3mf) · [Blender](scene.blend)
原150×110mm展示底座，照片近似非測量比例。STL無色；3MF／Blender有真逐面材。兩材標籤不是驗證兩色／四色耗材切片，未實際列印，無切片路徑。

## 重建與 QA
原build_model.py → colorize_model.py → export_appearance.py → validate_color.py；Blender render_color.py／verify_color_scene.py。完整隔離原build＋color重建、原bytes／全三角multiset、閉合正體積、3MF逐面材、scene重開、十圖1200×900及圖文hash。原依賴隔離使用，不改原碼；程序不替代人工來源核對。
單色預覽和舊驗證保留為歷程；目前保留 STL、3MF、Blender 與重建程式，不在本次展圖更新中變更。

## English scope

Partial color only: eight original triangles across the front faces and left returns of the two upper landings; 4,734 remain neutral. The ensemble represents the plaza-facing side, not the entire college. No geometry changes or physical print tests.

## 現行與歷史校驗

[現行 SHA-256](DISPLAY-SHA256SUMS) · [版本與校驗說明](CHECKSUM-SCOPE.md) · [影像來源與像素校驗](display/preview-proof.json)
