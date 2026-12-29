# 高大圖資主體｜前後屏板與前廊柱側面局部補淺

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%">

前斜視

</th>
<th width="33.33%">

後斜視

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/92be7f40012b8852fa83964d-640.webp" alt="前斜視" width="240">](display/full/preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="後斜視" width="240">](display/full/rear.webp)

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

[<img src="display/top-640.webp" alt="頂視" width="240">](display/full/top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="前屏與柱" width="240">](display/full/entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="反面屏" width="240">](display/full/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="未知屋面" width="240">](display/full/roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

十張皆為同一現行補色模型的 WebP 縮圖；點圖可查看 1200×900 原尺寸無損 WebP，與簽核 PNG 逐像素一致。[展示校驗與原簽核範圍](DISPLAY-CHECKSUM-SCOPE.md)。

**局部補色未完成：僅前後屏真外平面及三前廊柱淺色；主牆、窗背與未知面未完成。非2026現況，不含低館與長橋。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。同項目`nuk-library-main`／`count_delta=0`，不新增套數。



## 本次前廊柱側面補色

官方 view1 與 view3 可辨三根前廊柱為淺石色，斜照可見轉側。本次逐原箱體有限範圍核對全部頂點，取每柱14個原直立側面（含原正面2個），新增36面；不可見同柱背向面延續名義 #D1C7B3 屬推定。柱頂底、後廊柱、屏板厚邊與槽內、玻璃及混色主牆均不改，不把陰影當獨立材色。

[來源與範圍](FRONT-PIER-SOURCE-QA.json) · [獨立審核](FRONT-PIER-INDEPENDENT-QA.json) · [前一版說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/38caa43aef914829c7c7b59716926ab94d4c3f17/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-library-main/README.md)

## 材色範圍

前屏y-43.75真外平面125面、反屏y43.75真外平面127面，兩者x[-31.75,5.75]、z24..42.5，僅原刻槽之間剩餘表皮，不塗槽底與返側。另三前廊柱x-25/-13/-1、y-43.3原外露前面各2面，原有258面淺暖石灰色，本次加前廊三柱36側面，共294配色、12302面未核中性；**中性不是實景灰色證明**。

全部3246共面連通域uniform，不用bbox塗整屏箱體、不抹平原格槽。反柱遮蔽不複製前柱色。主粉磚牆與白基座原共面融合無材界，全牆中性，不以高度挑三角。長側窗背/粗網格/屋冠混金屬玻璃反光與近似，未整染銀或黑。屏內側、厚邊、槽底、屋面/設備/階/平台/基座均中性。

只圖資主體，排除低入口館／禮堂、長橋、樹及背景樓；材色邊界是有證範圍，不是真實不同材料接縫。原12596面、尺寸、STL及build字節不變，不增面、切色、移頂點，原近似幾何不由色審追認。

## 來源年代及權利

四張高大官網建築外照已親看；前後屏各有實照，不鏡推未見面。URL/hash見`COLOR-SOURCE-REGISTER.json`。**拍攝日期未確定，2003啟用不是拍攝日**；view2/3內嵌2002-01-01午夜疑預設重設不得採真拍攝，view1/4內嵌2007-01-12亦未獨立認證且無時區，不主張2002/2007或2026現況。

原照私存不公開、不貼圖；未見CC不沿repo license宣自由商用。HEX只是近似材色族，不是測量色票。

## 檔案、重建及 QA

`appearance.3mf`2展示材、`scene.blend`實面材、`color-mesh.npz`原頂點面與材索引。原STL無色、原build字節保留。原包OBJ存在且原字節保留。

[STL](model.stl) · [3MF](appearance.3mf) · [Blender](scene.blend) · [現行校驗表](SHA256SUMS) · [無損圖驗證](verify_current_webp.py) · [原簽核 PNG 圖集](https://github.com/hplin50643/taiwan-buildings-3d/blob/248d0f26bf5866b9cc7b4c89af0c8a5be026cbbb/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-library-main/README.md) · [原同版中文版存檔](https://github.com/hplin50643/taiwan-buildings-3d/blob/c685c6a5577c93f3262cf50c8a8b0aa35256565f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-library-main/README.zh-TW.md)

舊README另存`ORIGINAL-MONOCHROME-README.md`或`.zh-TW.md`、舊previews/QA保留作單色歷程非本次新審。依`requirements.txt`跑`python colorize_model.py`、`python export_appearance.py`、`python validate_color.py`；Blender跑`render_color.py`與`verify_color_scene.py`。原build+color全隔離重建目錄保留不刪。格式／三角multiset／封閉正體積見`COLOR-*QA.json`，重開`SCENE-QA.json`，10 張原 PNG 的雜湊綁定 `DELIVERY-QA.json`，父另人工終審。

**未實際列印。** 2展示材不是已驗四色切片工程，支撐／薄部強度／材料對應另驗。

## English limitations

Partial reference only: front125/reverse127 true screen outer-field triangles plus42 front pier vertical side faces (6 original and36 added);12302 neutral. Unseen same-pier continuity inferred. All3246coplanar components uniform; groove floors and sides unchanged neutral, no blanket boxfill or wall-height color cut. Original12596faces/STL/build bytes preserved, count_delta0. Main block only, excludes lowpavilion and longbridge. Capture dates unknown; default-looking2002EXIF is not reliable evidence,2003opening not capture,2007EXIF not independently authenticated. Not2026currentcondition and not full color. Source photos private. Not physically test-printed.

## Current bounded update

The original258 colored faces remain. Adds36 original vertical side triangles of three front piers, for294 colored and12302 unknown-neutral faces. Visible pale side returns are photo-supported; unseen same-pier continuity is inferred. Caps, rear piers, screen grooves, mixed walls and glazing are unchanged. Geometry and count unchanged; not fully colored or physically print-tested. The signed front-pier model is unchanged. The full-size lossless WebP files preserve the exact 1200×900 decoded pixels of the fixed signed PNG originals. The [display checksum note](DISPLAY-CHECKSUM-SCOPE.md) distinguishes the frozen release from the current gallery files.
