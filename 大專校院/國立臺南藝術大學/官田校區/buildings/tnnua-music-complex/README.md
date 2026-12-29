# 國立臺南藝術大學｜音樂系館 A–D 與第三、四宿舍相連樓群

**局部補色未完成：僅突出室四原前梃淺灰；玻璃、混磚灰樓體與其餘域未完成。非全色或2026現況。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。同項`tnnua-music-complex`／`count_delta=0`，官田校區A–D與相連宿舍保持同一原群，不拆多套。

<a name="現行模型預覽"></a>

## 模型預覽

由同一音樂系館 A–D 與第三、四宿舍相連樓群局部補色模型重繪核對。點圖可開啟 1200 × 900 無損 WebP。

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

[<img src="../../../../../docs/display/catalog/4bf8aff5d7e2dace5e4ba81a-640.webp" alt="正面斜視" width="240">](display/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="背面斜視" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正立面" width="240">](display/front.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

正面斜視

</td>
<td width="33.33%" align="center">

背面斜視

</td>
<td width="33.33%" align="center">

正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/back-640.webp" alt="背立面" width="240">](display/back.webp)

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

背立面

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

[<img src="display/top-640.webp" alt="頂視" width="240">](display/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="突出室四根前梃" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="前梃與未分色玻璃" width="240">](display/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂視

</td>
<td width="33.33%" align="center">

突出室四根前梃

</td>
<td width="33.33%" align="center">

前梃與未分色玻璃

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="未分色連廊與屋群" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

未分色連廊與屋群

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 材色範圍

只原突出練習室四根前梃x36/42/48/54，y−66，寬1.2、高8(z15.5..23.5)的完整朝外矩形各2面、共8面淺灰；全原頂點／矩形面積／共面域核驗，不盲套index，不切三角。其餘6654面中性，1942共面連通域同材。原粗梃不是照片密細框精確復刻，不新增grid或玻璃分界。

梃側／頂底／後、突出室皮／支柱／外階、窗背玻璃反光框混合全部中性；**中性不是實景灰色證明**。唯一照片不能把混紅磚／灰牆任分四平行量體及背院；四樓群／陽台／橋／屋皮皆中性，不能按重複碼複製實景材色。資料界線不是實景不同材縫。

原6662三角、尺寸、STL/build字節保持，不重建A–D或宿舍、不新增細框材界、不追認原照片估讀幾何為精測。

## 來源年代及權利

唯一成功官照`official-view1.jpg`已親看，能對應靠近外階的突出玻璃練習室與淺金屬窄框。其他來源曾逾時未讀，不拿失敗結果作色證。拍攝日未知，頁面2026查核／發布非capture，不宣2026完整現況。URL/hash見source register。原照私存不公開、不貼圖；未見CC不沿repo license推自由商用，HEX僅名義色族非實測。

## 檔案與 QA

[STL](model.stl) · [局部材色 3MF](appearance.3mf) · [Blender](scene.blend) · [校驗範圍](CHECKSUM-SCOPE.md)

`appearance.3mf`兩展示材、`scene.blend`真面材、`color-mesh.npz`原三角／材索引。原STL無色、原build字節保留。Immutable原包無OBJ，不冒稱原OBJ存在或保留。

較早單色圖與本次轉換前的重複說明只在固定版本查閱，不當作現版展示。依requirements執行`colorize_model.py`、`export_appearance.py`、`validate_color.py`；Blender跑`render_color.py`及`verify_color_scene.py`。原build+color全隔離重建保留不刪，3MF/STL三角multiset／封閉正體積／scene重開／10張1200×900綁定見COLOR-*QA、SCENE-QA、DELIVERY-QA；父另人工終審。

**未實際列印。** 兩展示材不是已驗四色切片工程，支撐、材料對應、薄部強度須另核。

## English limitations

Partial reference only: four complete original projecting rehearsal-room outward mullion rectangles8faces lightgray,6654neutral; all1942coplanar domains uniform. Frame sides/top/back, glassproxy, roomskin, four mixed brick-gray blocks, balconies, bridges, roof and rear courtyard unverified neutral. The sole successful official photograph has unknown capture date;2026page context is not capture/currentcondition. A–D plus connected dormitory remain one originalcomplex/count_delta0. Original6662triangles/STL/build preserved; no new frame grid or geometry validation. Source photo private, not physically test-printed.
