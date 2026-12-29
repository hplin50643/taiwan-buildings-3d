# 臺大社會社工館｜局部結構面參考補灰

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

現版模型預覽

</th>
<th width="33.33%" align="center">

現版模型預覽

</th>
<th width="33.33%" align="center">

現版模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="前斜視" width="240">](previews/front.webp)<br>前斜視

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="後斜視" width="240">](previews/rear.webp)<br>後斜視

</td>
<td width="33.33%" align="center">

[<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/left-640.webp" alt="左側" width="240">](previews/left.webp)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="display/right-640.webp" alt="右側" width="240">](previews/right.webp)<br>右側

</td>
<td width="33.33%" align="center">

[<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/band-undersides-detail-640.webp" alt="水平帶底面細節" width="240">](previews/band-undersides-detail.webp)<br>水平帶底面細節

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 2026-11-18 限定補色版

三道原水平帶底面的 6 個原三角，沿用低飽和灰。本次不增加套數、不改原始 STL 幾何，未補部位不代表實景材色。未實體試印。

[彩色 3MF](model-colored.3mf) · [可編輯 Blend](scene.blend) · [原 STL](model.stl) · [本版 3MF 相容性查核](3MF-COMPATIBILITY-QA.json) · [原建模與場景查核（歷史）](https://github.com/hplin50643/taiwan-buildings-3d/blob/7bae33932c6f065ff8bb0af5b5b210c43921bb21/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-sociology-social-work/independent-verification.json) · [現行檔案清單](display/release-files.json) · [SHA256SUMS](SHA256SUMS)


先前的 3MF 相容化僅補一個物件預設材質索引，嚴格 SDK 可讀取並在私有副本改色存回重開；原逐面色值、網格、Blender 與預覽不變。[公開相容化程式](source/normalize_3mf_compat.py)可重做此格式步驟。舊查核僅為建模檔案歷史，本版嚴格互通以新版相容性查核為準。

校級與校區封面使用現行 Blender 場景的原代表相機重繪。單棟七張圖也從同一場景重繪；各角度的構圖可和歷史渲染不同，不把兩次渲染當同一組像素。

工作區中斷後由固定GitHub基底 `8f90ae2478f00cce6832a07de537f7d333f6dbc0` 重新取得並查證製作，不是舊完成包位元恢復。

只處理中央三條既有水平帶的完整下表面（6三角面，合計182.400043 mm²），沿用既有灰色 #B6B8B0，灰色面由208增至214；既有其他局部灰色保持，其餘未完成區不擴色。x=-19..19、y=-29.6..-28、z=24/38/52，均為模型毫米不是實測尺寸。補色採已存在的灰色材質，不新增材質。底面來源支持屬同一構件連續性推論，不宣稱六面均由照片逐面直接證實。

原STL／OBJ位元不變，1574頂點／3244三角面。牆、玻璃、混合山牆、平台、柱腳、其他窗框與未知面均不改；未完成整棟外觀。原場景隱藏mesh告示與FONT標示保留但不渲染，不以刪除物件達到無字預覽。

模型為外觀近似，不是施工或測繪資料；攝影日期與現況未確立，色值不是材料量測。公開候選僅模型、預覽及來源URL/限制，私人照片或PDF不隨包公開。

`scene.blend`可編輯；`model-colored.3mf`是逐面外觀交換，不代表已拆分多料實體。`model.stl`／`model.obj`為原幾何；`face-colors.json`、`domain.json`、`palette.json`記錄材料面域。六張全景及一張裁切的低仰角水平帶底面細節在上表。低仰角圖僅為補充檢視，不改正式scene的原相機；灰與中性灰相近，不以預覽亮度當成量測色。完整重建腳本和基底保存在私人備份。

未做GUI切片、實體試印、支撐或組裝驗證。原建構程式不自動產生本次補色。

## 新版檢核限制
獨立驗證確認4個原材質、Camera、world、燈光、hidden backdrop、FONT curves及節點與可讀持久設定保留。僅6面及其背後索引由1改0、輸出路徑改動。Blender 4.3.2讀取UV Sculpt懸空工具指標會崩潰，因此該子域排除；執行期依賴圖及session欄位也排除，不宣稱全檔位元一致。

## 來源與權利

臺大官方2010影像路徑下三張[6010](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E9/IMG_6010.JPG)、[6011](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E9/IMG_6011.JPG)、[6012](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E9/IMG_6012.JPG)建築外照。2010路徑只是來源時期背景，拍攝日未獨立確認，不稱當今完整實測。精確hash及GO2225/獨審2224-v1見`COLOR-SOURCE-REGISTER.json`。

未確認CC授權，照片私存、不公開或作貼圖；原圖權利不被repo license取代，不保證商用。展示色不是精確色票。植物、人像、招牌不建模。

## 預覽重建與歷史核對

使用 Blender 4.3.2 在暫存目錄重繪，不覆寫模型或提交中間 PNG。現行 3MF 和 Blend 的材色逐面相符；既存 NPZ 是前版材色，現行模型相對它只變更同三道水平帶底面的六個面。

~~~bash
blender -b -t 5 scene.blend --python-exit-code 1 -P render_verified_previews.py -- --model "$PWD" --out /tmp/ntu-e9-previews
python3 verify_display.py --replay /tmp/ntu-e9-previews
sha256sum -c SHA256SUMS
~~~

像素校驗需安裝 Pillow。點縮圖可開無失真大圖；[相機、模型與像素校驗](display/preview-proof.json)保留原 PNG 的固定歷史位置及校驗值。舊 PNG、舊展示與技術報告不代表現行預覽；[原發布清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/7bae33932c6f065ff8bb0af5b5b210c43921bb21/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-sociology-social-work/COLOR-RELEASE-MANIFEST.json)、[舊畫廊](https://github.com/hplin50643/taiwan-buildings-3d/blob/7bae33932c6f065ff8bb0af5b5b210c43921bb21/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-sociology-social-work/README.md)與[原單色說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/7bae33932c6f065ff8bb0af5b5b210c43921bb21/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-sociology-social-work/ORIGINAL-MONOCHROME-README.md)依原始版本保存。
