# 成大南科台達大樓｜入口雨庇右薄立邊有限補色

局部材色仍未完成。保原10配色，新增雨庇右側垂直薄立邊2原三角/1完整連通共面域，合12配色、1366中性、1378原面。原x60、y−48.5..−40、z14.5..16兩面沿用index1名義淺石灰 #C4C0B2；原3palette逐項不變，其front fascia歷史名稱保留，新返面另列。不新增幾何，不改STL/build或未選材索引。

本次是基金會原公開1024×683照片重新逐像素檢視，不是新取得角度。原hash吻合，可分辨入口庇右薄立邊淡石族與下方暗腹、牆投影；只對應原近似盒體露出8.5mm深的有限右立面。原板總深17mm、厚1.5mm與真實比例/石縫未獲測量認證，HEX只是近似同構件材色族而非校準漆色。不取頂、底、左返、後截、入口柱/框、全高上白下灰混牆或窗玻璃。真石縫等微細構造仍未建，不因局部補色背書原幾何。

原基金會Flickr頁報taken2015-11-04/posted2015-11-24，未獨立驗證拍攝日，不稱2026現況。另取成大南科業務組首頁：外觀是圖文拼圖，其餘是室內，沒有提供本返面的新獨立外觀證據；Commons頁403未繞過、未用作證。原照片與裁切私人保存，不公開、不作貼圖，不推定商用再散布權。

全連通共面域同材，原0混域、本次無新增混域。47原檔逐Git blob核，原工程aliases保留，無原OBJ。三展示材非已驗三料切片，未實體列印。CANOPY-RETURN來源QA為固定pending-final快照，最終獨審另檔。以下原文含「只前面」/10面等是歷史版本，本次僅上述2面例外。

## 模型預覽

### 現行彩色模型預覽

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

[<img src="display/preview-640.webp" alt="總覽" width="240">](display/preview.webp)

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

[<img src="display/top-640.webp" alt="頂面" width="240">](top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="入口檐口" width="240">](entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="主體限制" width="240">](facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

入口檐口

</td>
<td width="33.33%" align="center">

主體限制

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋凸" width="240">](roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

屋凸

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

縮圖依現行模型重繪；點圖可放大。見[來源與影像校驗](display/README.md)。

## 原版說明與工程限制

### 成大台達大樓｜屋凸與入口檐口局部材色

**全高混牆、窗背與未知面未完成分色。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。只有屋凸前牆與入口檐口少量有據面補色，不是全館完成。

## 材色範圍
同 `delta-building` 原項目，same-item、count_delta=0。原1378三角面及STL/build_model.py字節完全不變，不切面、加構件、修改原幾何。原公開包無OBJ；不假稱保留未存在的原件。
- 屋凸真前壁 y1.5，8個原面近似暖白，不包括凹縫背板、側面或頂面。
- 入口獨立雨庇前fascia y−48.5，2面淺石灰，不包括雨庇頂底或入口柱／框。
- 其餘1368面中性：全高外牆上白／底灰石無分面，故全連續牆保中性；不得用z門檻挑曲面三角塗上白。窗背混細框／玻璃／內部反光也不整黑藍。
- 全共面連通域同材，無任意三角楔。未知側後、水平屋面、入口體、地台及凹口返面中性。色界是證據範圍，不是新增真實材接縫。
- 不新增水景、倒影、植栽、人物、樓梯或欄杆；本次補色不追認原近似幾何精度。

## 來源／日期與權利
台達基金會公開照片；Flickr頁稱Taken2015-11-04／posted2015-11-24，這是頁面記錄，**未獨立驗證拍攝日期，不稱現況精測**。只採公開外觀材色。
原照私人保存、不公開、不作貼圖；未確認CC或再散布授權，不保證商用。HEX只是展示色族，非校準色票。

## 格式與列印
[原STL](model.stl) · [材色3MF](appearance.3mf) · [Blender](scene.blend) · [原說明](ORIGINAL-MONOCHROME-README.md)
150×109mm照片近似展示底座，非精測比例。STL不含色；3MF與Blender真逐面材質。三材質標籤不是驗證過的三色／四色耗材切片，**未實際列印**，無切片工具路徑。

## 重建與 QA
原 `build_model.py` → `colorize_model.py` → `export_appearance.py` → `validate_color.py`；Blender執行 `render_color.py` 與 `verify_color_scene.py`。
原字節與三角multiset、閉合正體積、3MF材號、完整隔離原build＋color重建、scene重開、十圖1200×900與圖文hash核對。程序不代替人工來源判讀。
原單色previews/render/validation保留歷程，不當新材色QA；無刪除原件。
