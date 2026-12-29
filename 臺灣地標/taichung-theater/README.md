# 臺灣地標｜臺中國家歌劇院

## 模型預覽

### 彩色模型預覽

十張都是現行補色模型的實際渲染。先看縮圖，點圖可開啟 1200 × 900 無損 WebP。

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../docs/display/catalog/3278df116adc73f6e6952757-640.webp" alt="正面斜視" width="240">](display/preview.webp)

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

[<img src="display/rear-elevation-640.webp" alt="背立面" width="240">](display/back.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/west-640.webp" alt="西側" width="240">](display/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/right-elevation-640.webp" alt="東側" width="240">](display/east.webp)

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

[<img src="display/entry-detail-640.webp" alt="前凹窗近景" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/corridor-detail-640.webp" alt="左側凹窗近景" width="240">](display/corridor-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂視

</td>
<td width="33.33%" align="center">

前凹窗近景

</td>
<td width="33.33%" align="center">

左側凹窗近景

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋頂與右側碗殼近景" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

屋頂與右側碗殼近景

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 材質範圍與限制

原 26702 三角面、全部頂點、原比例與單體幾何不變。這仍是原照片分析曲線量體概化，不因色材而成為實測曲殼或精確幕牆。

- 前 y−40、左 x−65、右 x65 有證外皮及原曲面返回採灰白族；這些數字僅是原模型mm定位，不是實際尺寸標高。
- 原前凹背 y−36、左凹背 x−61 與右低入口封底採克制灰綠不透明外觀；真實玻璃反光／室內不可用此封底重建。既有梃完整原面灰色，不新增額外格子或把整片牆塗玻璃色。
- 右側原碗形凹殼灰白，原孔點亦同殼色，陰影由渲染形成，不用黑點偽造材質圖案。黃室內燈光與環境天空反射不取作牆／玻璃材料色。
- 原四個屋頂漏斗構件採完整灰白族，官照支持材質家族，但原位置、輪廓與尺寸仍近似。整片水平屋面沒有草地／步道拓撲，**不塗綠草、不畫新路徑**。後牆、後舞台箱、展示底座及未對位面中性。
- 以完整頂點、面中心與法線對原 primitive 曲面辨識，不按面重心切出假斜色。0.018mm辨識容差只協調原 simplify(.006)，不是實景精度。臨時原構件只供查面，不加入輸出、無新三角或切面。
- 官照拍攝日期未確證；名義色值未校準。未證面中性不代表現場灰漆，有色與中性邊界不必然是現場換材線。

## 格式與重建

[STL](model.stl) · [彩色 3MF](appearance.3mf) · [Blender](scene.blend) · [校驗範圍](CHECKSUM-SCOPE.md)

原 `model.stl`、`build_model.py` bytes 不變，原包沒有OBJ。原單材 `scene.blend` 私人稽核副本保留；公開同名scene為本次實際shader。STL不含彩色；`appearance.3mf` 四種逐面材質、`color-mesh.npz` 保原三角座標。四種外觀標籤不是已驗證四耗材切片工程；未實際列印、未執行切片器驗證。

```sh
python -m pip install -r color-requirements.txt
python build_model.py
python colorize_model.py
python export_appearance.py
python validate_color.py
blender -b -t 3 --python render_color.py
blender -b --python-exit-code 1 --python verify_color_scene.py
```

沿原requirements與Blender4.3.2，表面辨識另需rtree。隔離重建保留不刪。新QA為COLOR-FORMAT-GEOMETRY-QA、SCENE-QA、DELIVERY-QA、SOURCE-VISUAL-QA；七全景與三刻意局部細景。舊版證據與原始模型檔案的校驗範圍分開；重繪請在副本執行，產生的 PNG 是暫存。

## 來源與權利

- [交通部觀光署前外觀](https://www.taiwan.net.tw/att/1/big_scenic_spots/pic_A12-00235.jpg)
- [歌劇院官方屋頂花園](https://www.npac-ntt.org/dispUploadBox/PJ-/Ckeditor/20200303150605451.jpg)
- [歌劇院官方側向曲殼](https://www.npac-ntt.org/images/img-build-new-03.jpg)

來源hash與角色見COLOR-SOURCE-REGISTER.json。官網公開不等於CC或商用再授權；原照私人保留、不公開、不貼圖、不以儲存庫license再授權，不保證商用權利已清。僅建築外觀。

## 列印限制

150 × 116 mm 近似底座與毫米制模型；深凹口和屋頂邊緣可能需支撐。未實測現場尺寸、切片或實體試印；封閉網格不代表任何列印機可直接使用。
