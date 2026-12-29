# 國立中央大學機械館（工程三館）｜150 mm 外觀模型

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

[<img src="../../../../../docs/display/table-thumbnails/48ccf996d8bcfb24c089863a.webp" alt="彩色斜前" width="240">](display/front.webp)<br>彩色斜前

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a2d1f2d0b88a847abd2550c1.webp" alt="彩色近來源角度" width="240">](display/source-angle.webp)<br>彩色近來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/dbde7467905d23643d6a3b47.webp" alt="彩色正面" width="240">](display/elevation.webp)<br>彩色正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b6b685ca38b5e16ae90a320e.webp" alt="彩色背面（材色推估）" width="240">](display/rear.webp)<br>彩色背面（材色推估）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d6643956e2ea8114fbde846f.webp" alt="彩色左側" width="240">](display/left.webp)<br>彩色左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/2430cd2cb6f37d28cf013a0f.webp" alt="彩色右側" width="240">](display/right.webp)<br>彩色右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e844a492e4097d1e8cd3075b.webp" alt="彩色俯視（屋頂保留中性色）" width="240">](display/top.webp)<br>彩色俯視（屋頂保留中性色）

</td>
<td width="33.33%" align="center">

&nbsp;

</td>
<td width="33.33%" align="center">

&nbsp;

</td>
</tr>
</tbody>
</table>

點縮圖可開啟無失真原尺寸 WebP。七張均由現行 v2 彩色模型渲染。

### 照片近似彩色預覽

本次在原彩色上補 113 個原中性面：新讀 Commons 2014 與校方公共藝術現場照片，確認左高核可見面赭黃；完整左外平面沿用高核赭黃作連續性推估；主體完整背牆、分離端牆與既有窗洞回折延伸同構件近白灰。背面並無同視角實照，屬明示材料連續性推估。混材未分界的右外側大面、屋頂與未定區仍中性。


原三圖、geometry／尺寸／STL／OBJ／scene與首頁／校級選圖不變；原下部實牆不假畫整片玻璃。詳[來源與重建限制](APPEARANCE.md)。

此為公開外觀資料研究模型，非測繪、施工或正式切片檔。每棟獨立縮尺，含底座最長150 mm，不能直接當作同一比例校園拼圖。本檔尺寸約 150 × 126 × 79.8 mm。

## 保留的識別特徵
- 左側高樓梯核心、中央懸出教室翼與右側前伸翼
- 內縮下層長廊、入口雨棚柱與右側外梯
- 屋頂照片可見的兩組斜板輪廓，僅粗化提示

## 證據與簡化
- Commons2014與校方未知拍年的斜正面共同支持入口及外梯；背面、全翼深與屋頂完整設備配置無可靠觀察，保持簡化。
- 2014屋面可見斜板，不能据此宣稱完整現況太陽能陣列；模型僅兩個加厚楔形小體。
- 右翼支承與內縮窗帶、雨棚弧面改為粗化實體，不保證柱距、樓層高度。
- 舊機械系網頁搜尋可見「平面圖」清單，但實際圖檔未成功取得，不作尺寸證據。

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

0.2 mm幾何截面共 399 層，全部閉合=True。另以1 mm間距檢查0.8 mm XY形態開運算薄特徵，0 層損失面積超過1%；尖角也會被計入，見 thin-feature-check.json。這不是全域壁厚保證，也不是正式切片或試印。

底座平放。中央懸出翼、右翼挑出、低雨棚及深凹窗頂需支撐評估，雨棚立柱避免碰撞。建議先以0.4 mm噴嘴、0.2 mm層高在實際切片軟體檢查外壁、橋接、支撐可移除性與底板附著，再決定列印設定。小窗框、曲面尖端與薄簷口可能不完整重現；不得將幾何通過寫成「免支撐、保證可印」。

SHA256SUMS含可發布檔案雜湊。尚未實體試印。此為全校持續研究中的一件，不代表全校完成。

## 檔案下載與驗證

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend) · [中性 STL](model.stl) · [中性 Blender](scene.blend) · [Python 來源](build_model.py) · [完整驗證](validation.json) · [來源](sources.json) · [渲染對照](display/render-proof.json) · [展示校驗](display/SHA256SUMS)


以上是實際彩色模型渲染。rear 的完整後牆已作材料連續性推估，不代表同角度實景或已查證現況。相機視角不是精確地理方位。

## 截面數值方法修訂與補查

本發布包已直接採用canonical-edge-v2薄篩工具與結果，固定共邊插值方向，要求節點度數2、閉環及各Polygon有效，再做1 mm間距的0.8 mm XY開運算。舊版可能因共邊端點分開計算後取整而漏環，不能沿用舊面積值。這項修正不改STL、Blender或重建來源；真實薄特徵警示照常保留。

另以0.2 mm間距逐層補查閉環及Polygon有效性，共 399 層通過，見[有效性報告](contour-validity-check.json)與[可攜檢查程式](check_contour_validity.py)。這項較密補查沒有做薄篩開運算；薄篩採樣間距仍是1 mm。兩者都不是正式切片、試印或全域壁厚保證。

## 側背補色審核（color-v2）

歷史審核用：[同鏡位原正面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-mechanical/appearance-review-v2/original-front.png) · [同鏡位原背面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-mechanical/appearance-review-v2/original-rear.png) · [完整材料／幾何／邊界審核](appearance-review-v2/color-continuity-review.json)

原尺寸、484 頂點／980 三角面、transform、已彩面、全部 RGBA 與 roughness 不變。原三張單色 previews、STL／OBJ／scene、原 QA 和代表圖不替換。此次不新增窗洞、文字、條帶、磁磚或設備；保留原懸挑／雨棚支撐評估與尚未實體試印限制。
