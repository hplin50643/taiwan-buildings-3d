# 國立中央大學教學研究綜合大樓｜150 mm 外觀模型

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

[<img src="../../../../../docs/display/table-thumbnails/630df81e3ac9f99bf5a1d7f8.webp" alt="正面斜視" width="240">](display/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4ddb95403ba5b067d916b4db.webp" alt="右外側斜視" width="240">](display/source-angle.webp)<br>右外側斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9f367ab5aef4deaacf8c5529.webp" alt="正面" width="240">](display/elevation.webp)<br>正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7999d3e8cba47efa3b9fef7e.webp" alt="背面斜視" width="240">](display/rear.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0d46352583278483d24b9681.webp" alt="俯視" width="240">](display/top.webp)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/05d3967d2b1cb5c4a552f528.webp" alt="左側" width="240">](display/left.webp)<br>左側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/6b4c30e6cb34ab8ea907725d.webp" alt="右側" width="240">](display/right.webp)<br>右側

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend)


### 側背原面材料續色

保留全部原彩面，補色2,620個原中性三角面：左外側完整原牆、長窗與框條延續原右側材料，既有窗凹面延續灰米牆族，原背上跨梁補同族淺色。官方反向航拍顯示背端真有大型開口，原模型封口大面、露台人工切面與未知屋頂保中性。不套用旁側彩鱗大禮堂，不增加窗或構件。


原三圖、geometry／尺寸／STL／OBJ／scene與首頁／校級選圖不變；詳[來源與重建限制](APPEARANCE.md)。

此為公開外觀資料研究模型，非測繪、施工或正式切片檔。每棟獨立縮尺，含底座最長150 mm，不能直接當作同一比例校園拼圖。本檔尺寸約 134 × 150 × 69 mm。

## 保留的識別特徵
- 兩側平行教研翼與上部橫跨量體
- 大型挑空入口、內向廊道與圓形突出講堂
- 屋頂凹區和集中機電量體

## 證據與簡化
- 側窗採加厚框條與凹槽近似，非逐一等比例復刻。
- 本輪新增官方反向航拍可見背端大型開口；原模型把下部封成無界大面，這是原幾何簡化限制，保持中性且未改幾何。原上跨梁獨立背緣可沿淺色外牆家族補色。屋頂機電仍只保留主要體塊。
- 跨棟連通橋省略，圓形講堂與大禮堂是不同量體。

全部來源及照片/設計圖區分見 sources.json。來源原照片、PDF、內部對照圖不隨模型發布。照片年代不同，不聲稱完整2026現況。

## 檔案與重建
- model.stl：單一連通列印實體，單位毫米
- scene.blend：由交付STL匯入的可編輯網格（不是參數化BIM）；預覽材質只供展示
- build_model.py：可攜參數化量體來源，無需來源照片即可重建
- previews/front.png、rear.png、elevation.png：從實際STL渲染，不是設計效果圖；名稱為相機視角，非精確方位

使用 Python 3.12，依 requirements.txt 準備相依套件，Blender 4.3.2。

    python build_model.py
    blender -b -t 2 -P render_preview.py
    python validate_model.py
    python check_layers.py
    python check_thin_features.py

## 幾何檢查及列印限制
原始STL法線與繞序一致、水密、每邊兩面、頂點鏈單環、單連通表面、無分離內腔殼、正體積、乾淨重建同SHA-256、已存Blender/STL三角幾何一致，詳 validation.json（passed=True）。

0.2 mm幾何截面共 345 層，全部閉合=True。另以1 mm間距檢查0.8 mm XY形態開運算薄特徵，0 層損失面積超過1%；尖角也會被計入，見 thin-feature-check.json。這不是全域壁厚保證，也不是正式切片或試印。

底座平放。上方跨越中央大開口，必須在切片軟體評估可移除支撐；內廊及圓形突出體亦需檢查。建議先以0.4 mm噴嘴、0.2 mm層高在實際切片軟體檢查外壁、橋接、支撐可移除性與底板附著，再決定列印設定。小窗框、曲面尖端與薄簷口可能不完整重現；不得將幾何通過寫成「免支撐、保證可印」。

SHA256SUMS含可發布檔案雜湊。尚未實體試印。此為全校持續研究中的一件，不代表全校完成。

## 檔案下載與實際模型預覽

[STL](model.stl) · [可編輯 Blender](scene.blend) · [Python 來源](build_model.py) · [完整驗證](validation.json) · [來源](sources.json)


以上展示為本版彩色外觀模型的真網格渲染；rear所示灰色大封面是原模型錯缺大型開口的簡化，不能當作實物完整背牆。相機視角不是精確地理方位。

## 截面數值方法修訂與補查

本發布包已直接採用canonical-edge-v2薄篩工具與結果，固定共邊插值方向，要求節點度數2、閉環及各Polygon有效，再做1 mm間距的0.8 mm XY開運算。舊版可能因共邊端點分開計算後取整而漏環，不能沿用舊面積值。這項修正不改STL、Blender或重建來源；真實薄特徵警示照常保留。

另以0.2 mm間距逐層補查閉環及Polygon有效性，共 345 層通過，見[有效性報告](contour-validity-check.json)與[可攜檢查程式](check_contour_validity.py)。這項較密補查沒有做薄篩開運算；薄篩採樣間距仍是1 mm。兩者都不是正式切片、試印或全域壁厚保證。


## 本版原面補色與核對

[新版左側](display/left.webp) · [新版右側](display/right.webp) · [原版同相機正斜視](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-teaching-research/appearance-review-v2/original-front.png) · [原版同相機背向](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-teaching-research/appearance-review-v2/original-rear.png)。

[逐點逐面及材質值核對](appearance-review-v2/model-verification.json) · [完整面域／中性原因](appearance-review-v2/boundary-continuity-audit.json) · [本輪來源判讀](appearance-review-v2/source-register.json) · [九圖審閱](https://github.com/hplin50643/taiwan-buildings-3d/blob/c96ff68b7b35e9bae2fe88a6b208085ea6426149/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-teaching-research/appearance-review-v2/color-continuity-review.json) · [乾淨重建](appearance-review-v2/clean-rebuild-equality.json)。

原appearance-review保留為前版歷史；本版由appearance-review-v2及appearance-freeze.json綁定。原幾何QA、未試印及支撐限制不變。這套 2,620 面補色版的彩色 3MF、Blender 與預覽已收錄於本儲存庫；舊發布前清冊可在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/5494614cce5c2bc2ca9882f546a9825034010007/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-teaching-research/appearance-freeze.json)查閱。現行預覽以同一模型重繪，縮圖用 WebP，點擊可看無失真全圖。原圖與比對紀錄可於[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/c96ff68b7b35e9bae2fe88a6b208085ea6426149/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-teaching-research/appearance-review-v2/color-continuity-review.json)查閱；原始 QA 圖保留，模型沒有變更。
