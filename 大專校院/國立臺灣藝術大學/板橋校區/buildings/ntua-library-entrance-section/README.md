# 臺藝圖書館入口鄰段｜兩柱後半同構件銀灰延續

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

[<img src="../../../../../docs/display/catalog/d7861b63724b0128ef29e87b-640.webp" alt="總覽" width="240">](display/preview.webp)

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

[<img src="display/entry-detail-640.webp" alt="入口兩柱" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="左柱" width="240">](display/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

入口兩柱

</td>
<td width="33.33%" align="center">

左柱

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="右柱與柱帽交接" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

右柱與柱帽交接

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖查看 1200 × 900 無損 WebP；縮圖和大圖均來自同一版入口模型，最後三張為局部近照。

## 本次入口兩柱後半同構件銀灰延色

只將兩支既有銀灰支柱的後半 52 個原三角延用同一銀灰材料 0（#AEB3B5）。原前半 52 色面全部保留，現 104 面銀灰、17,578 面中性未知；不是全館或全外觀完成配色。17,682 原面、8,827 原點、原 STL 字節、面序與座標精確不變，150×100×89.5 mm 原示意尺寸不是測量比例。一個原入口鄰段，同項 count_delta=0。

兩柱原中心 x=−52/−16、y=−32，r=1.4 mm、z=3…25 mm，各 12 個原 24 邊柱後半弦面。以全部三頂點與完整共面域核對，不按形心截半。每原弦矩形扣除原中心(−34,−17)、半徑23 mm、64邊雨棚在z=23…25的接觸域；22域兩三角、2域四三角，共24完整有限域52面，不補造埋入區。解析182.3507323886 mm² 對原網格182.3507477571 mm²，差屬原float32；不改任何幾何、柱頂底、實心球代理、格柵、雨棚、玻璃或牆。

既有配色的來源紀錄使用校方日照 https://lib.ntua.edu.tw/wSite/public/data/f1664124832118.jpg 及夜照 https://lib.ntua.edu.tw/wSite/public/data/f1664174889180.jpg。日照可見圓柱銀灰環向表皮；隱藏後半只作同柱同材延續推論，不稱背面照片證實。夜照只核位置，不採藍黃照明作材料。EXIF2010-07-25時鐘／時區未驗，非2026現況。沿用名義色族，不是校準材料或金屬反射重建。原照私人保存，不入包、不作紋理。

原球體仍是透空鋼格球的實心近似，不能整球染銀充當實物。歷史版本與校驗參見下方的版本說明。原90採樣層、最大0.8mm開運算損失0.001468057597085358、無超1%層等既有工程記錄不重算亦不升級為可列印保證；未驗耗材分色、支撐、切片或實體試印。

新增 qa-continuous-column 保存本輪有限域、獨立二審與輸出補核、strict3MF零警告及編輯往返、Blender材質與頂點編輯存檔重開、原場景重渲染精確、ZIP孤立重建、十圖檢視。此處保留這些既有 QA 紀錄，未重做列印驗證。重建 python continuous-column-source/build_continuous.py；verify_exchange.py；Blender render_continuous.py、strip_previews.py、Blender verify_scene.py。色盤原名稱含front halves是歷史標籤，保留原字節；本次範圍以新域與新QA為準。

## 模型下載與驗證

[原幾何 STL](model.stl) · [局部材色 3MF](appearance.3mf) · [Blender 場景](scene.blend)

[現行 SHA-256](CONTINUATION-SHA256SUMS) · [歷史版本與校驗說明](CHECKSUM-SCOPE.md) · [影像來源與像素校驗](display/preview-proof.json)

STL 不含色。只展示既有入口鄰段，不是完整六層館舍；原包沒有 OBJ。配色不等於多料切片驗證。原照不公開、不用於貼圖，也不保證再散布或商用權利。

## English scope

Partial entrance section, not the whole library. Two supports have 104 nominal silver-gray triangles, including 52 previously inferred hidden faces using the same material. The other 17,578 faces remain neutral. This display update changes neither geometry nor materials. Not surveyed or physically test-printed.
