# 國立臺灣大學 舊體育館

## 模型預覽

### 側背面與屋頂補色版

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

前斜視

</th>
<th width="33.33%" align="center">

後斜視

</th>
<th width="33.33%" align="center">

正立面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/front.webp" alt="補色版前斜視" width="240">](appearance/extended/previews/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/rear.webp" alt="補色版後斜視" width="240">](appearance/extended/previews/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/elevation.webp" alt="補色版正立面" width="240">](appearance/extended/previews/elevation.webp)

</td>
</tr>
</tbody>
</table>

[彩色 3MF](appearance/extended/model.3mf) · [可編輯 Blender](appearance/extended/scene.blend) · [補色依據與推定範圍](appearance/extended/README.md) · [逐材質面數](appearance/extended/materials.json)

### 原版預覽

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

[<img src="../../../../../docs/display/table-thumbnails/ce9bbfe77604d4c5b28f739b.webp" alt="正面斜視" width="240">](display/front-current.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ce1ccf4874fa7dd7340d632e.webp" alt="背面斜視" width="240">](display/rear-current.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/940f1c95d8d12b41dc2cbd9a.webp" alt="正立面" width="240">](display/elevation-current.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/cc8e8b907c3101c6053872ce.webp" alt="頂視" width="240">](display/top-current.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[返回校區圖鑑](../../README.md) · [返回臺大總圖鑑](../../../README.md)

## 模型下載與配色

[外觀來源與限制](appearance/README.md) · [表面色 3MF](appearance/ntuoldgym-appearance.3mf) · [現版彩色 Blender](appearance/scene.blend)

依官方前後照片限定白灰端面、深中性開口屏格、灰綠玻璃及淺灰窗梃；後舞台捲門為灰橄欖金屬，不當玻璃，未見側面／屋頂中性。

現版包括後側大框主梁底條兩面延用同梁淺白的有限配色；樹遮部分為同梁推估，不延伸至相鄰部位；未重新測繪、補色或更動幾何。本模型為公開外觀近似，沒有重建室內，也未實體試印。

[下載 STL](model.stl) · [原單色 Blender](scene.blend) · [參數化來源](build_model.py) · [驗證結果](validation.json)

[新增34件列印幾何補查與細節警示](../../../qa/printability-20261013/README.md)

官方索引代碼 N14。公開外觀近似模型，非測繪或BIM。

## 範圍與比例
2010年官方前方與斜角照片，加上體育室後舞台照片的外觀近似。前後立面皆有實景依據；進深、屋面平整化及側窗數量為簡化估計，不宣稱現況實測。

保留辨識特徵：大矩形框架、中央高玻璃面、兩翼六組細孔屏牆、底層入口與後舞台中央實牆、兩側窗帶。屏牆孔數大幅減少並放大為有背牆凹孔。

尺寸 [150.0, 134.0, 51.0] mm，含底座最長150 mm。各館獨立比例，不是可拼接的共同尺度校園沙盤。尺寸、厚度、窗距均為照片目測和列印簡化，不是原建物實測。

## 列印
- 底座向下，毫米單位。參考起點：0.4 mm噴嘴、0.16–0.2 mm層高、3道外牆、15–20%填充。須依自己的切片器調整。
- 入口雨棚、後門雨棚和凹窗上緣需視切片結果局部支撐；細孔並非穿透館內。
- 新增細浮雕名義最小約0.9 mm；這不是全模型最小壁厚的測量結果。零碎設備、文字招牌、樹木、電線及細緻裝飾沒有加入。
- 門窗背牆與實心量體避免隱藏內殼；實際填充由切片器決定。
- 未實際列印；未用PrusaSlicer、Cura等生成工具路徑。不宣稱無支撐或無風險可印。

## 驗證與檔案
- model.stl、model.obj；scene.blend是由實際STL匯入的可編修網格。
- build_model.py為獨立參數來源；Python3.12，依requirements.txt裝依賴後執行python build_model.py。
- Blender4.3.2：blender -b -t 2 -P render_preview.py。工程驗證用的單色預覽（previews/front.png、rear.png、elevation.png）均直接渲染交付STL。
- python validate_model.py：原始法向、水密、流形邊／頂點、單一連通表面、無分離封閉內殼、正體積、150mm、獨立重建SHA256及已儲存Blender/STL三角幾何一致性。結果validation.json。
- python check_layers.py：每0.2mm水平截面幾何檢查，共 255 層，所抽樣截面全部閉合。首層採z=0.071mm避免重合平面退化，非實際列印首層設定。
- layer-check.json另記向下超45度面積指標與各層輪廓；它不是切片器、最小壁厚測試或實體試印。閉合截面不保證擠出連續、橋接、支撐可拆、床面附著或局部細節可印。
- SHA256SUMS可核對檔案；更改參數後需重建、重繪、重驗證。

## 公開來源
查閱及圖像像素檢視：2026-10-13。來源照片未隨檔重新散布。
- [臺大官方2010照片索引](https://homepage.ntu.edu.tw/~cpo/about_campus_archeitectureimage.html)
- [前方實景 5716](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N14/IMG_5716.JPG)
- [前方實景 5717](https://homepage.ntu.edu.tw/~cpo/2010photo/N/N14/IMG_5717.JPG)
- [臺大體育室後舞台](https://rent.pe.ntu.edu.tw/venues/?K=82)
- [後方實景](https://rent.pe.ntu.edu.tw/udf/1666689036012958500.jpg)
- [臺大官方建物索引，檢索標題2026-08-17](https://cpo.ntu.edu.tw/map/C_01_list.pdf)

照片版權屬原權利人；沒有轉授原建築設計或照片權利。不同拍攝日期不等於已核實目前全部外觀。

[現版模型檔案校驗](PUBLIC-MODEL-SHA256SUMS) · [展示校驗](display/SHA256SUMS)。
