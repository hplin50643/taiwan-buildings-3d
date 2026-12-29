# 成大學生活動中心｜西翼最低前域撤色勘誤

未完成全館配色。本次只將西翼最低前立面20原三角由深灰褐格網族index1撤為未知中性index3，835配色→815、1449中性→1469，共2284三角。完整連通共面域y=-42、x[-67,-33]、z3..10，由原z10白橫帶與上域分開；不是用重心切色，不新增幾何或材質，原四palette逐項不變。

原官方3358近照重新取得且hash吻合，實看入口層有灰藍柱、淺牆、捲門、門廊與暗處，不支持將整片當上方深灰褐格網。原四層粗盒沒有這些真材界，因此整域保守撤回中性；不宣稱每一面原色都錯，也不把20面改灰藍。部分實際暗材/陰影可能與舊色接近，但原拓撲不能分離，這是刻意保守損失。沒有原獨立成功廳柱可供精準補色，更不拿主樓白柱代替。

官方虛擬校園id6公開panorama08/node1外觀cube3可交核最低入口與上格網區別，來源XML日期2021/10/19僅未獨驗metadata。node2/3是室內照片，不用作外觀色證。主要撤色依據是原3358像素重審，不宣稱新拍攝角度或2026現況；原素材網2025上傳非拍攝日。

三個上層西前域、原白橫帶、凹窗背與返面、主樓/階梯等所有其他材索引保持。未選範圍不獲新增材色或幾何認證。原3個混材連通共面域（face adjacency、normal dot>.999999）逐域及材索引完全保持，無新增混域，非全域共面一致。

47原檔逐Git blob核，原STL/build與工程aliases字節保留。原L形及極簡四層盒/階梯/實欄代理限制仍在，不是實測或建築現況保證。四展示材非已驗四料切片，未實體試印。照片/tiles/頁面私人保存，不公開貼圖、不改素材網署名及非商用條款。WEST-GROUND-WITHDRAWAL來源QA固定pending-final快照，最終獨立審核另檔。以下原說明與色數僅歷史。

## 模型預覽

### 現版彩色模型預覽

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

[<img src="display/preview-640.webp" alt="整體" width="240">](display/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="後斜" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

整體

</td>
<td width="33.33%" align="center">

後斜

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

[<img src="display/west-640.webp" alt="西面" width="240">](display/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/east-640.webp" alt="東面" width="240">](display/east.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背面

</td>
<td width="33.33%" align="center">

西面

</td>
<td width="33.33%" align="center">

東面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/top-640.webp" alt="頂面" width="240">](top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="階梯" width="240">](entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="西前面" width="240">](facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

階梯

</td>
<td width="33.33%" align="center">

西前面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋面" width="240">](roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

屋面

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[圖片校驗與重繪](display/README.md)記錄目前彩色預覽及其來源。點擊上方縮圖可開啟原尺寸預覽。

## 原版說明與工程限制

**同項目 count_delta = 0；原2284三角面、STL與建模程式不變。** 保留原L形簡化模型，只補有證材色。未知西側長牆、背面與屋頂中性；照片中的黃色小板與精細金屬網沒有對應面域，不虛構貼色格。


## 材色範圍

- 3373官方實拍支持主廊柱、階梯、露台框與前粗帶為淺灰／暖白色族。舊模型粗帶不是實景金屬網細格，本次不新增面、不畫零星黃色格板。
- 3358成功廳正面深灰褐網與白灰細邊，僅對應既有西翼前平面與凸出水平細帶。原四層盒／窗列仍高度概化，不宣稱照片驗證其層數或幾何精度。
- 成功廳灰藍入口柱在舊模型沒有唯一對應元件，**不移套到右側主廊白灰柱**。招牌、文字及未建門扇不新增。
- 既有淺凹背底以深灰陰影示意；照片混有窗門與開廊，故不把整條廊道說成藍玻璃或通透空間復原。
- 未證西側長牆、背面與廣大水平屋頂保中性。色碼為日照照片色族近似，未校色；2025-02-05是上傳日，不是確證攝影日或2026現況。

## 彩色格式與重現

[appearance.3mf](appearance.3mf) 為毫米、四個基本材質逐面指派；[scene.blend](scene.blend) 保存實際材質。原 [model.stl](model.stl) bytes不變，STL自身不含色。原包沒有OBJ，不假稱有原OBJ交付。

四個外觀材質**不等於已驗證四色耗材切片專案**。未實際列印、未測切片匯入與耗材對應，支撐及原薄件限制仍有效。

```sh
python build_model.py
python colorize_model.py
python export_appearance.py
python validate_color.py
blender -b -t 2 -P render_color.py
blender -b --python-exit-code 1 -P verify_color_scene.py
```

撤色與現版 QA 見 [交付審核](WEST-GROUND-WITHDRAWAL-DELIVERY-QA.json)與[獨立審核](WEST-GROUND-WITHDRAWAL-INDEPENDENT-QA.json)；早期配色 QA 留作歷史。隔離重建目錄保留、不刪檔。[原單色說明](ORIGINAL-MONOCHROME-README.md)、舊previews/、render_preview.py、validation.json等是原單色歷程，不代替新版材色證據；不要用舊renderer覆寫新場景。

## 來源與權利

實看成大素材網官方照片 [3373全貌](https://material.ncku.edu.tw/picture.php?/3373)、[3358成功廳正面](https://material.ncku.edu.tw/picture.php?/3358)。來源署名**成大素材網；外國語文學系－蔡美慧**。保留素材網非商業利用及署名條款。原照／頁面僅私人研究、不隨模型公開、不作紋理；專案授權不重新授權原素材，不保證商用或第三方建築設計權利。

原外觀模型是照片估計收藏模型，非測繪、工程或精確BIM；門窗為淺凹浮雕，不含內部。比例各棟獨立、不能據此拼接校園。補彩不提高原幾何的量測可信度。
