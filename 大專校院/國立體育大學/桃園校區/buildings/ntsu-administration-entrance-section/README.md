# 國立體育大學｜行政教學大樓中央入口段

## 模型預覽

### 彩色外觀與下載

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

[<img src="appearance/previews/front.webp" alt="彩色模型前斜視" width="240">](appearance/previews/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/previews/rear.webp" alt="彩色模型後斜視" width="240">](appearance/previews/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/previews/elevation.webp" alt="彩色模型正立面" width="240">](appearance/previews/elevation.webp)

</td>
</tr>
</tbody>
</table>

[彩色 3MF](appearance/model.3mf) · [彩色 Blender](appearance/scene.blend) · [配色依據與推定部位](appearance/README.md)

公開照片能辨識的構件依實景配色，未入鏡的側背構件按相同材質延續。各角度的證據與推定分區見配色說明。

### 原始預覽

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

[<img src="../../../../../docs/display/table-thumbnails/c2550ddf557bd0bffe046577.webp" alt="正面" width="240">](previews/front.webp?raw=true)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bef487795fe4e520bdd13577.webp" alt="背面" width="240">](previews/rear.webp?raw=true)<br>背面

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

**範圍：局部段，非全棟。此為自建可列印外觀近似，不是測繪成果。**


## 幾何與來源界線
保留中央高塔、上方鏤空孔、中央玻璃分格、雙圓柱深門廊與兩側各三跨立面。未涵蓋完整左右側翼、庭院與後棟。

入口進深、側翼截取寬度及高度均依照片近似。未知背側採平整切面，沒有補造規則窗陣。

官方2023年9月校圖確認本校為桃園市龜山區文化一路250號的國立體育大學（NTSU），不是臺中的國立臺灣體育運動大學（NTUS）。來源照片攝影日期未載；PDF、頁面與上傳日期不能代替拍攝日期。2026工程文件是預定進度，不證明當日施工或完成狀態。後側未知的出入口與後勤附屬物均未補造。

## 檔案與重建
- [model.stl](model.stl)：毫米，底座朝下；最長含底座150 mm，各館獨立近似比例。
- [scene.blend](scene.blend)：由交付STL匯入，可編修的網格；不是外觀照片的合成效果。
- [build_model.py](build_model.py)：參數化Python原始碼，自建形體，未下載第三方3D模型。
- [requirements.txt](requirements.txt)：重建環境套件版本；Blender 4.3.2用於渲染。
- [render_preview.py](render_preview.py)：由實際 STL 產生正面、背面、立面與頂視，供獨立驗證及重建。
- [sources.json](sources.json)：URL、可支持特徵與來源年代限制。第三方原照片、PDF不在公開包。

在副本中執行 `python build_model.py` 重建 STL。用 Blender 4.3.2 與 Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py`，可輸出正、背面 900 × 800 無損 WebP，不覆寫交付的 Blender。正面頁面使用與本儲存庫學校、校區索引共用的 640 像素縮圖；點任一圖可看同角度原尺寸。正、背面無損 WebP 的 RGBA 像素與原 PNG 完全相同，詳見[像素校驗](WEBP-PREVIEW-PROOF.json)。

原 PNG 放在固定歷史版本：[正面](https://github.com/hplin50643/taiwan-buildings-3d/blob/333d902234271bff391ef5309bd89d8e6c784930/%E5%9C%8B%E7%AB%8B%E9%AB%94%E8%82%B2%E5%A4%A7%E5%AD%B8/%E6%A1%83%E5%9C%92%E6%A0%A1%E5%8D%80/buildings/ntsu-administration-entrance-section/previews/front.png?raw=true) · [背面](https://github.com/hplin50643/taiwan-buildings-3d/blob/333d902234271bff391ef5309bd89d8e6c784930/%E5%9C%8B%E7%AB%8B%E9%AB%94%E8%82%B2%E5%A4%A7%E5%AD%B8/%E6%A1%83%E5%9C%92%E6%A0%A1%E5%8D%80/buildings/ntsu-administration-entrance-section/previews/rear.png?raw=true) · [原交付清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/333d902234271bff391ef5309bd89d8e6c784930/%E5%9C%8B%E7%AB%8B%E9%AB%94%E8%82%B2%E5%A4%A7%E5%AD%B8/%E6%A1%83%E5%9C%92%E6%A0%A1%E5%8D%80/buildings/ntsu-administration-entrance-section/SHA256SUMS.txt)。如需重建原始 PNG，可加 `--archive-png-dir /path/to/output`，程式會先核對原始 SHA-256。

## 列印限制
雙圓柱門廊頂板、中央高塔鏤空與深入口上緣可能需支撐。

支撐是否需要及放置位置須由切片軟體與印表機設定判斷。此模型有實體內芯以避免封閉內腔，並不模擬室內觀眾席或可進入建築空間。細部與玻璃以加粗浮雕／實體凹槽表達。建議先看實際工具路徑，再試印小範圍。**數位QA不等於Cura／Prusa工具路徑或實體試印，不保證免支撐或保證列印成功。**

## 可重跑QA
- [validate_model.py](validate_model.py) → [validation.json](validation.json)：原始STL法向／繞序、每邊兩面、vertex link單環、水密、正體積、單一表面殼、來源重建SHA與Blend/STL幾何一致。
- [check_contour_validity.py](check_contour_validity.py) → [contour-validity-check.json](contour-validity-check.json)：z=.071起，每0.2mm檢查閉合degree2及個別／組合Polygon valid，遇到invalid直接失敗，無repair fallback。
- [check_thin_features.py](check_thin_features.py) → [thin-feature-check.json](thin-feature-check.json)：canonical fail-closed v3，每1mm、0.8mm opening參考寬度篩檢。這不是全面最小壁厚或切片分析。
- [qa-summary.json](qa-summary.json)：逐程式退出碼与數位QA摘要。
- [SHA256SUMS.txt](SHA256SUMS.txt)：此件交付逐檔校驗。
