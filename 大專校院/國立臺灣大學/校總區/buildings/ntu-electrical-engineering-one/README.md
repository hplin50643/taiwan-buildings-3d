# 國立臺灣大學 電機一館（主要前棟）

## 模型預覽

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

[<img src="../../../../../docs/display/table-thumbnails/a7cf995e0f24291071464095.webp" alt="正面斜視" width="240">](appearance/previews/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/02e440d47074c9d3f19f7679.webp" alt="背面（未見處維持中性）" width="240">](appearance/previews/rear.webp)<br>背面（未見處維持中性）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e42b8be257f7003297d000a7.webp" alt="正立面" width="240">](appearance/previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ab74ad340ec3f0d2a8695383.webp" alt="俯視" width="240">](appearance/previews/top.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[返回校區圖鑑](../../README.md) · [返回臺大總圖鑑](../../../README.md)

## 現行八材質外觀版（2026-11-14）

[表面色 3MF](appearance/ntuee1-appearance.3mf) · [可編輯外觀場景](appearance/scene.blend) · [配色界線與重建](appearance/README.md)

入口原下三階的踏面與前立面共 12 個三角面採近似灰色，平台、側裙及地坪不改。模型只涵蓋主要前棟；未核實的背面、主屋頂與未建附屬量體不補推測色。 縮圖可點開原尺寸無失真 WebP。

## 幾何與列印檔案


[下載 STL](model.stl) · [原幾何驗證場景](scene.blend) · [參數化來源](build_model.py) · [驗證結果](validation.json)

[新增34件列印幾何補查與細節警示](../../../qa/printability-20261013/README.md)


官方索引代碼 N22。公開外觀近似模型，非測繪或BIM。

## 範圍與比例
僅依2010官方照片可辨認的主要長形前棟；不包括未證實的後方附屬量體。背面刻意留白，進深和正面窗距為目測，不能作全棟BIM或2026外觀現況。

保留辨識特徵：不對稱入口屏牆、三層窗組、細長立柱、平屋頂出簷與入口大雨棚。屏牆真實細密圖紋改粗方孔淺凹，不複製未見裝飾。

尺寸 [150.0, 65.0, 43.20000076293945] mm，含底座最長150 mm。各館獨立比例，不是可拼接的共同尺度校園沙盤。尺寸、厚度、窗距均為照片目測和列印簡化，不是原建物實測。

## 列印
- 底座向下，毫米單位。參考起點：0.4 mm噴嘴、0.16–0.2 mm層高、3道外牆、15–20%填充。須依自己的切片器調整。
- 入口大雨棚與屋簷可能需局部支撐，屏牆下方凹入口有背牆；窗口皆為實心背襯。
- 新增細浮雕名義最小約0.9 mm；這不是全模型最小壁厚的測量結果。零碎設備、文字招牌、樹木、電線及細緻裝飾沒有加入。
- 門窗背牆與實心量體避免隱藏內殼；實際填充由切片器決定。
- 未實際列印；未用PrusaSlicer、Cura等生成工具路徑。不宣稱無支撐或無風險可印。

## 驗證與檔案
- model.stl、model.obj；scene.blend是由實際STL匯入的可編修網格。
- build_model.py為獨立參數來源；Python3.12，依requirements.txt裝依賴後執行python build_model.py。
- Blender4.3.2：blender -b -t 2 -P render_preview.py。此流程渲染的單色圖只作幾何驗證，非本頁展示。
- python validate_model.py：原始法向、水密、流形邊／頂點、單一連通表面、無分離封閉內殼、正體積、150mm、獨立重建SHA256及已儲存Blender/STL三角幾何一致性。結果validation.json。
- python check_layers.py：每0.2mm水平截面幾何檢查，共 216 層，所抽樣截面全部閉合。首層採z=0.071mm避免重合平面退化，非實際列印首層設定。
- layer-check.json另記向下超45度面積指標與各層輪廓；它不是切片器、最小壁厚測試或實體試印。閉合截面不保證擠出連續、橋接、支撐可拆、床面附著或局部細節可印。
- SHA256SUMS可核對檔案；更改參數後需重建、重繪、重驗證。

## 公開來源
查閱及圖像像素檢視：2026-10-13。來源照片未隨檔重新散布。
- [臺大電機系正式系館身份](https://web.ee.ntu.edu.tw/about6.php)
- [臺大官方2010照片索引](https://homepage.ntu.edu.tw/~cpo/about_campus_archeitectureimage.html)
- [官方前方與斜角實景 5756](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5756.JPG)
- [官方前方與斜角實景 5757](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5757.JPG)
- [官方前方與斜角實景 5758](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N22/IMG_5758.JPG)
- [臺大官方建物索引，檢索標題2026-08-17](https://cpo.ntu.edu.tw/map/C_01_list.pdf)

照片版權屬原權利人；沒有轉授原建築設計或照片權利。不同拍攝日期不等於已核實目前全部外觀。


## 展示圖校驗

四個角度由現行模型重新渲染，與固定版原 PNG 像素相同。[來源與像素紀錄](display/preview-proof.json) · [現行公開檔案 SHA-256](PUBLIC-MODEL-SHA256SUMS)。安裝 Pillow 後可執行 `python verify_display.py`；重繪請在暫存副本作業。
