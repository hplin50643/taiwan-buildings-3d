# 圖書館臨湖前翼與轉角段｜國立中興大學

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

[<img src="../../../../../docs/display/table-thumbnails/9255437913a45399950c5ac9.webp" alt="正斜視" width="240">](appearance/front.webp)<br>正斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a35c54f74fc48ab4e18778f0.webp" alt="來源角度" width="240">](appearance/source-angle.webp)<br>來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7c255ea326982a0b9d434ce0.webp" alt="立面" width="240">](appearance/elevation.webp)<br>立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1882855412b52d4dc673adc4.webp" alt="背向" width="240">](appearance/rear.webp)<br>背向

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/dbbe4e488fe64bb3b281f4d7.webp" alt="左側" width="240">](appearance/left.webp)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/cba8159f4e97ab84e72fc518.webp" alt="右側" width="240">](appearance/right.webp)<br>右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/99e7b3148f9c5e6a6b3e4004.webp" alt="上視" width="240">](appearance/top.webp)<br>上視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看無失真大圖。七張皆由目前彩色模型渲染，與 STL 使用相同幾何。

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend)

校本部公開外觀近似模型，局部建築段。含底座尺寸 150.00 × 72.00 × 91.00 mm，最長150mm。各件獨立縮放，不能直接組成等比例校園。


### 左端既有外牆補色 v2

左端真實外牆與既有3長／4短窗槽，依原前翼／右端的米灰牆和暗灰綠窗色延伸，共102個原中性三角面。左端精確色值屬合理近似，沒有新增窗陣或幾何。原已著色面不變。

**背面為人為截斷／剖切面，不是真實背立面，維持中性。** 屋頂、設備量體及標示牆亦保留原狀，不為求全彩虛構外觀。不宣稱全館完成或2026現況。

[修補前正面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E8%88%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nchu-library-lakeside/appearance-review-v2/before-front.png) · [修補前背面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E8%88%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nchu-library-lakeside/appearance-review-v2/before-rear.png)

[材料來源與限制](APPEARANCE.md) · [逐面保留檢查](appearance-review-v2/model-verification.json) · [乾淨重建](appearance-review-v2/clean-rebuild-equality.json)。原STL、scene及四張鎖定預覽不變，沒有實體試印。舊appearance-review為歷史v1審核。

## 保留特徵與範圍
前翼左端水平遮陽條、中間較高垂直標示牆、右側長向密集直窗條、上層退縮帶窗與大挑簷、屋頂階梯狀量體及保留的退縮平台。

僅臨湖前翼及兩端可見轉角，依前/斜正面與空拍照片自建；不含未知的全館後翼與背立面。屋頂進深、設備房和端牆窗分組為近似；模型後側是人為截斷面。未使用1980年「馬桶座」舊館量體。

僅以公開建築外觀自建，並非測繪復刻；未使用他人3D網格或室內房間配置。未宣稱全館、全校完成。

## 來源與年代
[實拍 1](https://commons.wikimedia.org/wiki/File:National_Chung_Hsing_University_Library%2C_Aug_2024.jpg)。其他校方來源及每項支持特徵見 [sources.json](sources.json)。只依照片年代還原可見部分，不宣稱2026完整現況。原照片不随本模型重新散布。攝影日、相簿更新日、活動日期明確區分；未以效果圖代替已建實景。

## 檔案與數位檢查
- [model.stl](model.stl)：毫米制單一實體
- [scene.blend](scene.blend)：由交付STL匯入的可編輯網格；[build_model.py](build_model.py) 是參數重建來源
- [validation.json](validation.json)：原STL法向/繞序、正體積、水密、每邊兩面、vertex-link單環、單一連通表面、獨立重建SHA和Blend三角形幾何一致
- [valid-sections.json](valid-sections.json)：455個0.2mm層距斷面，起始z=0.071mm，每個輪廓及組合Polygon均閉合有效，未修補invalid
- [layer-check.json](layer-check.json)：閉合輪廓與向下表面數值
- [thin-feature-check.json](thin-feature-check.json)：0.8mm參考寬度形態opening輔助篩查，1.0mm層距、z=0.071mm；最大面積損失比例0.001332，無超過1%的取樣層

## 列印限制
底板朝下；可從0.4mm噴嘴、0.2mm層高開始檢查。水平遮陽條1.0mm厚並接回周邊牆及窗梃；頂層矮欄牆1.2mm；立面窄窗是附牆凹槽，非孤立細杆。大屋簷、遮陽條及入口柱廊需支撐/橋接檢查。

以上是數位幾何QA，並非真正切片器工具路徑或實體試印；不能保證可印或免支撐。0.8mm形態篩查不是全面最小壁厚或橋接能力證明。縮小模型會改變所有細節厚度，應重新檢查。

## 重建與驗證
Python 3.12依 [requirements.txt](requirements.txt) 安裝依賴，執行 build_model.py。以Blender背景模式執行 render_preview.py，產生實際STL預覽和scene.blend。依序執行 validate_model.py、check_layers.py、check_valid_sections.py、thin_canonical_v2.py；各程式退出碼都應為0，validation.json全部checks需為true。任何失敗都停止發布。

[現行檔案校驗碼](SHA256SUMS) · [展示圖重繪校驗](CHECKSUM-SCOPE.md)

STL SHA-256：d3bcec9ffe099589582209d4807e1c9dc27fb314b2cad652fca3158ca05e3885

[校區圖鑑](../../README.md) / [學校入口](../../../README.md)


## 2026-11-13 局部材色修正

本次僅右上箱體前向完整連通共面域26面，由未知改為近似淺冷灰（#C9CBC7）；原6材值及其餘3288面保持。色族依臨湖航拍構件外觀近似，非校準色或特定板材鑑定；窗數、比例和未建細節仍是粗代理，不含窗背、回折、屋頂、側面及人工後截面。

本段更新上述原版本的局部材色範圍；原APPEARANCE與歷史審核的數量、範圍依其原版本解讀。幾何、原STL／scene、鎖定預覽與七張原生視圖的相機和照明不改。不是全館復色、測繪、校準材質或2026現況認證；照片日期不確定，不由文件日期推定拍攝日。原工程、薄件與支撐限制仍有效，未實體試印或完成切片工具路徑驗證。

本次公開交付只包含模型、材質、必要重建腳本、預覽與必要說明／校驗；來源原照片、私人比較及完整研究審核資料不隨包發布。當前產物範圍見[校驗說明](CHECKSUM-SCOPE.md)。
