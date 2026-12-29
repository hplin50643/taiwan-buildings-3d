# 雲旭樓主樓段

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="50%" align="center">

正面

</th>
<th width="50%" align="center">

背面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="50%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/02c53d35f6deec4e5da51512.webp" alt="主樓正面外觀" width="240">](appearance/previews/front.webp)<br>主樓正面

</td>
<td width="50%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bd531c6e1776316008e5e0ba.webp" alt="主樓背面外觀" width="240">](appearance/previews/rear.webp)<br>背面，僅三樓中央窗下牆面補色

</td>
</tr>
</tbody>
</table>

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](appearance/display/preview-proof.json)記錄本版 WebP 與模型雜湊。

國立雲林科技大學／斗六校區。本件為公開來源推估的外觀縮模，不是測繪成果。涵蓋範圍：古蹟群中三層主樓與兩端樓梯；不含斜接連廊、工場、附屬房舍及後增電梯。

## 建物沿革

本段為 1968 年雲林國中創校時興建的校舍；雲科大於 2003 年將舊行政大樓命名為雲旭樓，2010 年列為雲林縣定古蹟，2021 年完成主體修復及再利用修復工程。沿革見[雲林縣政府](https://www.yunlin.gov.tw/News_Content.aspx?n=1244&s=384110)與[國家文化記憶庫](https://tcmb.culture.tw/zh-tw/detail?id=20100830000001&indexCode=BOCH_CountryCulture_11)。上述為建物沿革，不是參考照片拍攝日期。

## 最新外觀版：既有正面與三樓中央窗下背牆

[配色、來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/yunsyu-appearance.3mf) · [可編輯場景](appearance/scene.blend)

正面保留 2023 年公開照片支持的七材質版。背面僅依 2024 年照片補色三樓中央窗下兩個既有三角面；其餘背面、端梯及折板屋頂仍為中性。原 STL、製造 QA 與模型幾何未改。

## 下載與重建
- [可列印模型 model.stl](model.stl)：單位毫米，含底座最大邊不超過150毫米，本件尺寸約 150 × 72 × 55.6 毫米。
- [可編輯場景 scene.blend](scene.blend)：直接匯入交付STL的可編輯網格；[參數建模腳本](build_model.py)是幾何重建來源。
- [依賴版本](requirements.txt) · [來源及年代](sources.json) · [逐檔SHA256](SHA256SUMS)

Python 3.12安裝 requirements.txt 後執行 python build_model.py。Blender 4.3.2執行 blender -b -t 2 -P render_preview.py，會由實際STL生成正、背、頂視圖並保存scene.blend。各建物獨立縮放，不能直接視為共同校園比例。

## 保留的外觀
- 主樓五個約450公分結構開間，連同兩端樓梯，參照校方2024年平面。
- 保留五跨折版屋頂、三層前廊、深退室內牆面與底層中央貫通入口。
- 保留二樓透空欄杆、三樓實心欄板、端部梯間，窗框加粗並接回實體牆。

## 推估與範圍限制
- 這是局部主樓段，不是完整雲旭樓古蹟群或全校模型。
- 官方 2023 年修復後正面照片與 2024 年平面支持主要造型。2024 年修復後背面照片只用來確認一小塊牆的淺色外觀；背窗高、分格、端梯及局部立面仍是近似。
- 折版頂高、樓高、欄杆厚度為比例估計；背面窗格按平面開口位置簡化，不能當作歷史測繪圖。
- 斜接連廊、原工藝工場、傳達室、保健室／廚房、新增電梯、雕像、庭園及2025新停車場未納入此件。

## 列印與驗證
底座朝下、STL單位選毫米。前廊長跨、端部樓梯與門廊需要檢查支撐；欄杆已加粗至1.2毫米，但仍需小心處理與試印。 數位檢驗並不等於Cura／PrusaSlicer實際工具路徑或實體試印，沒有保證可印或免支撐。

- [原STL／重建／Blend驗證](validation.json)：原始面法向、繞序、正體積、水密、每邊兩面、頂點link單環、單一連通表面及無分離內腔殼均通過。
- [逐層驗證](layer-check.json)：z=0.071毫米起，每0.2毫米共278層；節點degree2、各環與合成Polygon均valid，遇invalid會失敗退出，沒有buffer(0)或make_valid修補。
- [0.8毫米參考寬度薄特徵篩檢](thin-feature-check.json)：每1毫米取樣，0.4毫米半徑opening最大面積損失 0.294%。只屬局部平面輔助篩檢，不是全面最小壁厚分析。
- [總結](qa-summary.json) · [原網格驗證腳本](validate_model.py) · [0.2毫米輪廓腳本](check_layers.py) · [薄篩腳本](check_thin_features.py)

驗證命令依序為 python validate_model.py、python check_layers.py、python check_thin_features.py。只有三項exit 0且validation／layer-check的checks全true才算這一版通過。

參考照片、平面與PDF的權利仍屬各原作者／機關，本資料夾只分享自建幾何、腳本、實際STL渲染與來源連結。
