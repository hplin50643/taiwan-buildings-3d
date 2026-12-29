# 國立臺灣大學 博理館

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

[<img src="../../../../../docs/display/table-thumbnails/8be4d7fc7fc4932f58163332.webp" alt="正面斜視" width="240">](display/front-current.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a7afda49648ee8e57c4b9d1e.webp" alt="背面斜視" width="240">](display/rear-current.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/709dec832ea663a9d322e538.webp" alt="正立面" width="240">](display/elevation-current.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/62557ab502717831a46275bc.webp" alt="頂視" width="240">](display/top-current.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[返回校區圖鑑](../../README.md) · [返回臺大總圖鑑](../../../README.md)

## 模型下載與配色

現版維持八種顯示材質，入口四階踏面及前立面共16面為限域灰色近似；未知右端、背面及圓核心仍是中性。 未更動幾何或配色，也未實體試印。

可見灰褐牆板、奶油細帶、淺灰藍凹窗及銀灰窗梃仍保留；圓核心的既有網格沒有對應材質界線，不任意分面。

[彩色 3MF](appearance/ntubory-appearance.3mf) · [目前 Blender 色版](appearance/scene.blend) · [外觀來源與限制](appearance/README.md)

[下載 STL](model.stl) · [Blender 場景](scene.blend) · [參數化來源](build_model.py) · [驗證結果](validation.json)

本件新增closed/valid與薄篩結果見本資料夾valid-sections.json、thin-feature-check.json。

範圍：七層主體外觀，依2004落成承包商與2010校方照片；已見前立面/左短端保留，未知背面及右短端簡化。

## 來源與模型
- 七層矩形主樓
- 上部兩排窄窗及中間三層玻璃面
- 底層兩層高偏右大開口
- 開口左側可見圓柱形外部核心
- 橫向細帶與左短端窄窗

承包商明列地上7層，2004完工；其所引廣藝條目誤寫1993未採用。主體尺寸只是照片估計，不把26.4m單一格子梁跨距當全棟寬度。

## 簡化與不確定性
- 窄窗節奏及分格數視覺概化，不是施工尺寸
- 中央三層玻璃區以較深整片凹區、連續水平窗帶表達，省略細密玻璃豎框以區別兩旁狹窗
- 背側/右短端無充分照片，維持素面與粗量體
- 天花格子梁細格省略，非內部模型
- 圓核心只表達公共外觀，不含室內設施

外觀照片推估，非測繪/工程模型。成品尺寸[150.0, 86.0, 104.69999694824219]mm，每件獨立最長150mm，不能作同尺度校園拼接。

## 列印與驗證
底層大開口寬55mm、高29mm，須充分可移除支撐；圓核心與屋頂實體相接，不能視為可免支撐橋接。附牆橫條高0.75mm、框1mm、階梯0.65mm；先在真正切片器檢查是否保留。 底座朝下，先以0.4mm噴嘴/0.2mm層高檢查工具路徑。未作真正切片器測試或實體試印。

原STL拓撲、原法向、單一連通封閉表面、正體積、重建雜湊及Blender幾何一致性全通過。0.2mm截面closed/valid報告見valid-sections.json；1mm抽樣0.8mm參考opening薄篩見thin-feature-check.json，這只是輔助幾何指標，不是完整壁厚分析。

## 公開證據
- [公開來源1](https://www.chunglin.com.tw/index.php?f=content&mn=1&module=product&tid=186512)
- [公開來源2](https://picture.smartweb.tw/4021/prod/title_186512.jpg)
- [公開來源3](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E6/IMG_5996.JPG)
- [公開來源4](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E6/IMG_5995.JPG)
- [公開來源5](https://homepage.ntu.edu.tw/~cpo/2010photo/E/E6/IMG_6016.JPG)
- [公開來源6](https://eecs.ntu.edu.tw/zh_tw/Introduction/History/History/intro1_2)
- [官方索引](https://cpo.ntu.edu.tw/map/C_01_list.pdf)，2026-08-17版，代碼E6。

來源照片只查閱、不重新散布。展示圖由現版 Blender 模型渲染；根層原單色 PNG 僅留作幾何 QA。

## 重建
以requirements.txt列依賴執行python build_model.py；Blender 4.3.2+執行blender -b -P render_preview.py；python validate_model.py檢查原STL、獨立重建與場景。check_valid_sections.py及thin_canonical_v2.py均接受model.stl和輸出資料夾兩參數。

[現行外觀公開校驗](PUBLIC-MODEL-SHA256SUMS) · [展示校驗](display/SHA256SUMS)
