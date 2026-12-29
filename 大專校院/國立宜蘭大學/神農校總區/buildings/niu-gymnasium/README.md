# 國立宜蘭大學｜體育館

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

[<img src="../../../../../docs/display/table-thumbnails/592e3f22d09e0de966945557.webp" alt="正面斜視" width="240">](display/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/80b222d7fe16d7ab3f3f038f.webp" alt="背面斜視" width="240">](display/rear.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/37e06b02023067c116619c0d.webp" alt="正立面" width="240">](display/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ee79d6b04f62aa402a3f8497.webp" alt="來源角度" width="240">](display/source-angle.webp)<br>來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8bcc5ae331f8eccc901cb811.webp" alt="左側" width="240">](display/left.webp)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ffe1f999f570cd2fa0eaa000.webp" alt="右側" width="240">](display/right.webp)<br>右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/49262e36927cda00bcb92b1a.webp" alt="俯視" width="240">](display/top.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend)

這是神農校總區體育館的校史外觀近似模型，未重現後加的屋頂光電設備。最新局部補色沿用既有灰白材質，處理場側最高兩扇窗上下凹口的 8 個原中性面。外觀尺寸與幾何未改；側背、屋面或缺乏材質分界的區域仍有推估。[配色範圍與依據](APPEARANCE.md)有詳細說明。

## 模型與下載

[STL下載](model.stl) · [可編輯Blender](scene.blend) · [原始網格OBJ](model.obj)


- 尺寸：145 × 150 × 66.1 mm（包含3mm底座；STL實測值以validation.json為準）
- 範圍：神農校總區體育館本體與相連行政翼為一件；不包括西側另建的半戶外多功能運動廣場、戶外田徑場，亦不是宜蘭運動公園體育館或城南擬議小巨蛋。
- 保留特徵：場側逐列不等寬窄窗組、六個可見高度帶（含低位露出玻璃）、中央寬窗帶與兩片壁畫位置的實牆、兩段角落退台、z60高館與z46較低側翼、5個拱鋸齒形屋頂輪廓、側翼透空天井、另一入口淺弧高拱門及後退玻璃、上方兩層開放框架與寬階梯。
- 每件獨立比例，不可直接和其他模型組成同一真實比例校園。

## 列印提示

- STL採毫米，底座朝下。先於切片器確認模型尺寸、平台接觸及支撐。
- 可用0.2mm層高與約0.4mm噴嘴作切片起點，但未完成Cura/Prusa等工具路徑或實體試印。
- 拱門、上兩層開框、露台與玻璃入口出簷可能需要支撐；高拱的薄水平區需實際工具路徑檢查，並確認支撐能由門洞移除。
- 入口主柱2.8mm、弧拱門框進深3.8mm、露台欄緣1.7mm；細窗條1.1–1.2mm均接實體背板/框緣。v3 opening最高損失約0.153%，本件無>1%抽樣層；此值不代表全面最小壁厚或實體試印通過。
- 切片器、材料、機器設定及縮放都會影響成果；縮小後需重新檢查薄件。

## 來源與不確定性

詳細來源及照片年代見[sources.json](sources.json)。取閱日2026-10-13。公開包不含來源原照片/PDF。

- 以校史p159–161多方向實拍和官方B1–5F逃生圖自建；照片個別攝影日期未知，PDF建立於2020。不是2026現況測繪。
- 運動空間用途的1–3樓不能當作外觀窗排；依完整場側實拍建立六個可見高度帶，低位玻璃及樹遮部分仍為估計。
- p160原始實拍有4個相連拱鋸齒輪廓與右方間隔後1個；5個沿進深的延伸長度、屋頂後端與隱藏設備按平面比例近似，未取得完整屋頂施工圖。
- 2018年體育館百葉窗與牆面更換已完工。[校務基金總說明](https://actwww3.niu.edu.tw/webppr/P11319GENINFO_C.PDF)記載體育館屋頂光電於2018年9月設置；本模型未重現後加光電板與其支架，因此不可宣稱2026屋頂設備已完整重現。
- 2024節能PDF拱面旁太陽能板照片未標棟名，不能單靠此圖斷定本館精確板陣位置；待有具棟別的新空拍再另作屋頂修訂。
- 長背牆和部分側翼窗列缺完整新照片，主要按平面及可見短立面推估；大空間以實心量體表現，沒有室內球場、管線或金屬細欄杆。

## 重建與數位QA

1. Python 3.12環境安裝 [requirements.txt](requirements.txt)。
2. 執行 python build_model.py，自建[STL](model.stl)和[OBJ](model.obj)。
3. Blender 4.3.2 執行 blender -b -t 2 -P render_preview.py，從actual STL匯入、渲染並儲存scene.blend。
4. 執行 python run_all_checks.py。任何驗證非零退出或checks不全為true都停止，不能發布。

- [生成腳本](build_model.py) · [STL渲染腳本](render_preview.py)
- [原始STL/獨立重建/Blend檢查](validation.json)：水密、原始法向、每邊兩面、頂點link單環、單一連通外表面、正體積；未修補輸入。
- [0.2mm逐層檢查](layer-check.json)：331層，固定z=0.071mm起點，degree2閉合，個別和合成Polygon都必須valid；禁止repair後繼續。
- [薄特徵輔助檢查](thin-feature-check.json)：1mm層距、0.8mm參考寬度opening；不是全域最小壁厚保證。使用已核SHA的canonical fail-closed v3原腳本。
- [綜合QA](qa-summary.json) · [驗證入口](run_all_checks.py) · [逐檔SHA256](SHA256SUMS)

幾何QA不等於工具路徑驗證或實體試印。正確處理的source_rebuild_hash_matches及blend_stl_geometry_agree見validation.json。

## 展示圖校驗

7 張 WebP 大圖與目前補色模型重新渲染的原 PNG 像素一致。README 使用 640 像素寬縮圖，點圖可開啟原尺寸大圖。[重繪比對](display/render-proof.json)記錄每個視角的校驗值。先前的多份說明與展示 PNG 可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/736bf3026c31f6b225e26ba547199ba8439fef06/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%AE%9C%E8%98%AD%E5%A4%A7%E5%AD%B8/%E7%A5%9E%E8%BE%B2%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/niu-gymnasium)追溯。
