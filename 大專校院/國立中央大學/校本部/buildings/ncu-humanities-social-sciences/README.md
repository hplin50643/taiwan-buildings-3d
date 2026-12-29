# 國立中央大學人文社會科學大樓｜150 mm 外觀模型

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

[<img src="../../../../../docs/display/table-thumbnails/fae4f6dd22aa8c63c76e5dc6.webp" alt="彩色斜前" width="240">](display/front.webp)<br>彩色斜前

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/cfb80dc02620a4aa0354a9a9.webp" alt="彩色近來源角度" width="240">](display/source-angle.webp)<br>彩色近來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/48da99c749b8038338329ea3.webp" alt="彩色正面" width="240">](display/elevation.webp)<br>彩色正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/273f89ce2da104028daef303.webp" alt="彩色背面（材色推估）" width="240">](display/rear.webp)<br>彩色背面（材色推估）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/3d50550719a6dde896367ccd.webp" alt="彩色左側" width="240">](display/left.webp)<br>彩色左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d8a49feef00c7b5314140dfe.webp" alt="彩色右側" width="240">](display/right.webp)<br>彩色右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/74559089a9556ae47647932a.webp" alt="彩色俯視（屋頂保留中性色）" width="240">](display/top.webp)<br>彩色俯視（屋頂保留中性色）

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

點縮圖可開啟無失真原尺寸 WebP。七個視角均核對現行彩色模型，模型幾何與材質未重改。

### 分構件連續補色

本次實看九典建築師五張外觀照片；劇場內景另行排除。119個原中性面沿原構件延伸既有材料：低翼赭黃、塔殼粗灰、高翼／後翼淺米灰及院面原槽側壁；所有原彩面與原RGBA／roughness不變，不增加窗格或幾何。右低翼近前外牆有實照支持，遠段及其餘外側／後回折是明列的同構件推估，未證實完整後立面或2026現況。混合凹槽背板、屋頂、底座與未辨識面保留。詳[來源與限制](APPEARANCE.md)。

[原版／本版同相機審核比較](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-humanities-social-sciences/appearance-review-v2/comparison.png)（每列左為原版，右為本版）。原始中性 STL／OBJ／Blender、尺寸及原始列印 QA 不變。

此為公開外觀資料研究模型，非測繪、施工或正式切片檔。每棟獨立縮尺，含底座最長150 mm，不能直接當作同一比例校園拼圖。本檔尺寸約 150 × 146 × 88.8 mm。

## 保留的識別特徵
- 左側高教研翼、後轉折翼與右側低劇場塊圍成院落
- 左前細長高塔與直向狹窗、右前突出橫向窗盒
- 庭院空橋、架高平台及沿劇場前方斜向外梯

## 證據與簡化
- 建築師多角度照片清楚呈現正面及庭院，但未完整涵蓋外側背面；外側與背面仍保留原模型的簡化形體，翼長、院深與高度皆目測。
- 前梯/平台位置、台階數與比例為可列印概略近似，不作樓層或建築尺寸測繪。
- 細欄杆、文字標誌、庭前藝術品、內部劇場均省略；照片中劇場內景未拿來虛構外觀。
- 作品頁年度2006–2011與校方2012啟用報導口徑不同；照片無日期，2024上傳目錄不是拍攝年。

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

0.2 mm幾何截面共 444 層，全部閉合=True。另以1 mm間距檢查0.8 mm XY形態開運算薄特徵，0 層損失面積超過1%；尖角也會被計入，見 thin-feature-check.json。這不是全域壁厚保證，也不是正式切片或試印。

底座平放。空橋、平台、窗盒、樓梯旁矮牆及屋頂小框架需要切片檢查支撐和細節。建議先以0.4 mm噴嘴、0.2 mm層高在實際切片軟體檢查外壁、橋接、支撐可移除性與底板附著，再決定列印設定。小窗框、曲面尖端與薄簷口可能不完整重現；不得將幾何通過寫成「免支撐、保證可印」。

SHA256SUMS含可發布檔案雜湊。尚未實體試印。此為全校持續研究中的一件，不代表全校完成。

## 原建築設計者
九典聯合建築師事務所／張清華，依建築師作品頁及校方報導。

視角說明：建築師的院落照片呈現內側；previews/rear.png呈現外側背面，兩者不是同一視角。外側背面未復原窗陣與精確分區，本次僅按原閉合翼體延伸基礎材色；不能用院落照片宣稱背立面已核對。

## 檔案下載與驗證

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend) · [中性 STL](model.stl) · [中性 Blender](scene.blend) · [Python 來源](build_model.py) · [完整驗證](validation.json) · [來源](sources.json) · [渲染對照](display/render-proof.json) · [展示校驗](display/SHA256SUMS)


以上展示為交付彩色外觀模型的渲染；rear所示未知背側簡化，不代表有同視角實景佐證。相機視角不是精確地理方位。

## 截面數值方法修訂與補查

本發布包已直接採用canonical-edge-v2薄篩工具與結果，固定共邊插值方向，要求節點度數2、閉環及各Polygon有效，再做1 mm間距的0.8 mm XY開運算。舊版可能因共邊端點分開計算後取整而漏環，不能沿用舊面積值。這項修正不改STL、Blender或重建來源；真實薄特徵警示照常保留。

另以0.2 mm間距逐層補查閉環及Polygon有效性，共 444 層通過，見[有效性報告](contour-validity-check.json)與[可攜檢查程式](check_contour_validity.py)。這項較密補查沒有做薄篩開運算；薄篩採樣間距仍是1 mm。兩者都不是正式切片、試印或全域壁厚保證。
