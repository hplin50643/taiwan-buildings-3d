# 國立宜蘭大學｜時習大樓

神農校總區外觀近似模型，一棟一組，模型最長 150 mm（含 3 mm 底座）。不是測繪、竣工圖、結構工程或保證可列印的模型。保留五層量體、深 U 形前庭、D 形露台與圓弧頂蓋、兩側窄窗、梯間、入口門廊與寬階梯。與其他建築模型不共用真實比例。

## 模型預覽

七個視角皆取自 2026-11-13 窗側有限補色版。點圖可開全尺寸無失真 WebP。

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

[<img src="../../../../../docs/display/table-thumbnails/7d97d556710324cf4bafd041.webp" alt="正斜視" width="240">](display/front.webp)<br>**正斜視**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/5c2506773ef97540d0d5c525.webp" alt="原參考角度" width="240">](display/source-angle.webp)<br>**原參考角度**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b7c856c78a67366a9206c810.webp" alt="正立面" width="240">](display/elevation.webp)<br>**正立面**

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/f288681bedb0b5f1e2a1095d.webp" alt="背向" width="240">](display/rear.webp)<br>**背向**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/12887e858a77991f6d06487f.webp" alt="俯視" width="240">](display/top.webp)<br>**俯視**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c0cc4a4c1bc4fa315c66cac3.webp" alt="左側" width="240">](display/left.webp)<br>**左側**

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4c704e5d31b734dfd8bddf43.webp" alt="右側" width="240">](display/right.webp)<br>**右側**

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 下載與模型範圍

- [彩色 3MF](appearance.3mf) · [彩色 Blender 場景](appearance.blend) · [現行展示 SHA-256](DISPLAY-SHA256SUMS)
- [不含色 STL](model.stl) · [原始網格 OBJ](model.obj) · [供重建的原幾何 Blender 場景](scene.blend)
- 約 150 × 111 × 65 mm；精確輸出尺寸見 [validation.json](validation.json)。
- 最新版本沿用前版大面積外牆補色，只在門廊上方兩個原窗切口，把 4 個連續側域中尚中性的 8 面延續為既有淡色磁磚。其餘 8,616 面、6 種材質值和幾何不變。這是同構件材質推估，非重建實窗深度。深院、D 形露台內側、屋頂、服務核心與其他無證據部位仍保留原本設定。
- [補色與資料限制](APPEARANCE.md) · [前版材色 QA](appearance-review-v2/color-continuity-review.json) · [展示檢查與歷史範圍](DISPLAY-QA.md)

## 列印提示

- STL採毫米，底座朝下。先於切片器確認模型尺寸、平台接觸及支撐。
- 可用0.2mm層高與約0.4mm噴嘴作切片起點，但未完成Cura/Prusa等工具路徑或實體試印。
- D形露台、門廊頂、外挑檐口可能需要支撐；請以底座朝下，在實際切片器確認支撐位置與可移除性。
- 露台側牆約1.7mm、板厚1.7mm、弧廊直柱2.3mm，入口柱2.5mm，屋頂女兒牆1.7mm；小型貼牆橫框有實牆背板。
- 切片器、材料、機器設定及縮放都會影響成果；縮小後需重新檢查薄件。

## 來源與不確定性

詳細來源及照片年代見[sources.json](sources.json)。取閱日2026-10-13。公開包不含來源原照片/PDF。

- 官方校史p154同時收錄舊正背照片和較新入口照片，個別攝影年月不明；不稱2026全館實拍。
- 樓層依舊完整照片可見五排窗與官方1–5F平面交叉核對；主入口近照不是唯一樓層依據。
- 以公開平面核U形庭院與D形露台，未取得立面測量，窗距、屋頂設備和左右細節為近似。
- 2025工程紀錄列時習新設防墜欄杆；本模型不精刻無法確定當期形式的細欄杆。

## 重建與數位QA

1. Python 3.12環境安裝 [requirements.txt](requirements.txt)。
2. 執行 python build_model.py，自建[STL](model.stl)和[OBJ](model.obj)。
3. Blender 4.3.2 執行 blender -b -t 2 -P render_preview.py，從actual STL匯入、渲染並儲存scene.blend。
4. 執行 python run_all_checks.py。任何驗證非零退出或checks不全為true都停止，不能發布。

- [生成腳本](build_model.py) · [STL渲染腳本](render_preview.py)
- [原始STL/獨立重建/Blend檢查](validation.json)：水密、原始法向、每邊兩面、頂點link單環、單一連通外表面、正體積；未修補輸入。
- [0.2mm逐層檢查](layer-check.json)：325層，固定z=0.071mm起點，degree2閉合，個別和合成Polygon都必須valid；禁止repair後繼續。
- [薄特徵輔助檢查](thin-feature-check.json)：1mm層距、0.8mm參考寬度opening；不是全域最小壁厚保證。使用已核SHA的canonical fail-closed v3原腳本。
- [綜合QA](qa-summary.json) · [驗證入口](run_all_checks.py) · [原發布雜湊（固定提交）](https://github.com/hplin50643/taiwan-buildings-3d/blob/be7f16349c52647f8359eada9ea4d4e86cac0809/大專校院/國立宜蘭大學/神農校總區/buildings/niu-shixi-building/SHA256SUMS)

幾何QA不等於工具路徑驗證或實體試印。正確處理的source_rebuild_hash_matches及blend_stl_geometry_agree見validation.json。

全校及全國尚未完成。本件不能表示全校建築已製作。
