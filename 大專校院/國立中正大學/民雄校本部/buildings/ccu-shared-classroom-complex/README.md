# 國立中正大學｜共同教室大樓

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

[<img src="../../../../../docs/display/table-thumbnails/47eb3e5b00d638a50b68a2bf.webp" alt="彩色模型正面斜視圖" width="240">](appearance/front.webp)<br>彩色模型正面斜視圖

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d37fdc5c8e535f1c4de1b800.webp" alt="彩色模型來源角度" width="240">](appearance/source-angle.webp)<br>彩色模型來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/81ed7dad5051ec34ceae92a8.webp" alt="彩色模型正立面" width="240">](appearance/elevation.webp)<br>彩色模型正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/2e2a8a9965308be4d46578ea.webp" alt="彩色模型背面" width="240">](appearance/rear.webp)<br>彩色模型背面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/f3d558ff44e28b6e84d190b9.webp" alt="彩色模型左側" width="240">](appearance/left.webp)<br>彩色模型左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d4b3debf01e6abaf3a713f24.webp" alt="彩色模型右側" width="240">](appearance/right.webp)<br>彩色模型右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0593eb0e476ed6ae0b6d56c8.webp" alt="彩色模型頂視" width="240">](appearance/top.webp)<br>彩色模型頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看無失真大圖。

彩色模型：[3MF](appearance.3mf) · [Blender](appearance.blend)。

民雄校本部。完整地上量體的自建近似模型，並非測繪複製品。依官方既有實照與114年度防災平面重建双翼進深、前後橫翼、側向連接體、中央開放空間、低入口柱廊及高低屋面。後立面沒有清楚資料，僅保留量體與屋頂，不虛構窗陣。

原 sources 記錄之公告曾列2026年8月11日至12月31日部分教室施工時程；本輪未重新核對公告或工程狀態，不推定目前仍在施工或已完工。本件不代表整修後竣工現況，也不代表全校建築已完成。

### 側背面配色延伸 v2

在既有正面粉磚、灰白框帶與灰綠窗背基礎上，為側牆、後牆、院落牆與同類斜屋頂延伸一致的色系。**側背面屬合理近似，並非逐面實照確認**；不新增原本不存在的後窗。平頂、入口頂蓋及底座保留中性。所有原已著色面不變，幾何與尺寸不變；詳細依據與限制見[配色說明](APPEARANCE.md)。

上方七張圖由目前彩色版場景的實際網格渲染；其幾何與交付 STL 一致，並非來源照片或另做的展示幾何。

## 檔案與尺寸

- [model.stl](model.stl)：毫米，含底座150 × 60.16 × 42.45 mm，底座厚2.25 mm，最長邊150 mm。
- [scene.blend](scene.blend)：可編輯實際STL網格；Blender單位毫米。
- [build_model.py](build_model.py)：參數化自建來源。主要原始量體建成後依平面長寬與照片立面比例縮放，非校方實際尺寸。
- [requirements.txt](requirements.txt)：重建環境；Python 3.12、Blender 4.3.2+。
- [sources.json](sources.json)：可查來源、年代、不確定部分與特徵決策。
- [qa-summary.json](qa-summary.json)、[validation.json](validation.json)、[layer-opening-check.json](layer-opening-check.json)、[layer-component-check.json](layer-component-check.json)、[thin-feature-check.json](thin-feature-check.json)、[open-space-check.json](open-space-check.json)：數位驗證。
- [SHA256SUMS](SHA256SUMS)：逐檔校驗。

## 重要特徵與限制

最高五層與較低四層肩部區別建模。前面最高層四跨中的磚面與三組窗依實照分開處理；主柱、窗中框、樓帶、弧形上帽與三角山牆均為真實幾何。中央及兩側凹處未用實心平台塞滿；門廊保留通行空間。後面、部分遮蔽低層與屋頂背坡仍有簡化。沒有地下室、室內、招牌小字、設備或景觀。

## 列印與重建

底座朝下。0.4 mm噴嘴／0.2 mm層高僅為參考；門廊梁底、凹口與屋簷可能需要支撐，請在自己的切片器檢查。窗框和屋脊為縮尺細節，不宜再大幅縮小。屋脊採1.1 mm寬平頂避免零厚尖端。0.8 mm opening篩查每層損失均低於1%，這仍不是完整最小壁厚量測。

依requirements安裝後，執行python build_model.py，再執行blender -b -t 4 -P render_preview.py。執行python run_all_checks.py可重做全部驗證。請在可写入的工作副本重建，不覆寫已凍結檔案。

原STL單一連通表面、每邊兩面、vertex-link單一環、正體積、原法向、獨立重建SHA以及Blend幾何一致均檢查。每0.2 mm、起始Z=0.071 mm的原網格截面，逐個與合成Polygon均直接驗證有效，遇錯非零退出，沒有輪廓修補回退。另逐0.2 mm檢查每個原Polygon在0.8 mm erosion及opening後皆保留且不分裂；附逐1 mm canonical v3 opening與真院落／凹入口射線檢查。前簷帶下緣避開上排窗洞，防止薄跨窗連接。

數位QA不等於Cura／Prusa實際工具路徑或實體試印，不保證無支撐或任何材質都可列印。第三方照片/PDF沒有放進公開包。


## 2026-11-13 局部材色修正

本次僅原入口帽梁底完整連通共面域26面，由未知改為近似淺米灰（#C5C2B6）；原9材值、其他面及幾何保持。原平面未建真實格板、燈孔及凹格，單色僅近似天花背景，不表示所有構造同一實材。梁側、坡頂、後側較低連通梁不擴色，原側背推估與缺後立面照片限制保持。

本段更新上述原版本的局部材色範圍；原APPEARANCE與歷史審核的數量、範圍依其原版本解讀。幾何、原STL／scene、鎖定預覽與七張原生視圖的相機和照明不改。不是全館復色、測繪、校準材質或2026現況認證；照片日期不確定，不由文件日期推定拍攝日。原工程、薄件與支撐限制仍有效，未實體試印或完成切片工具路徑驗證。

此處展示目前彩色模型，不混入舊版比較圖；未新增第三方來源照片或私人審核材料。當前產物範圍見[校驗說明](CHECKSUM-SCOPE.md)。
