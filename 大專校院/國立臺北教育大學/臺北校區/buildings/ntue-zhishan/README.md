# 國立臺北教育大學｜至善樓

## 模型預覽


臺北校區。自行以Python實體布林建立外觀／量體近似，未下載第三方3D模型；不是測繪、施工圖或館內重建。

### 照片材料近似彩色預覽

官方正面／背側兩張實照支持前、後與窄窗側的磚色大面、原真窗背灰綠混合表觀及雨遮紅前緣／米灰底面。本輪以三面同族磚牆為依據，將原 −X 素面及背部窄翼兩側垂直回折延伸同色，明列推估；屋頂、雨遮寬頂及未證細部保持中性。只賦原完整面，不新增窗格、校名或設備；遮蔽區同牆材料延伸是近似，不是逐處實照。

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center"></th>
<th width="33.33%" align="center"></th>
<th width="33.33%" align="center"></th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d4d1995406a74e485d79f55e.webp" alt="正斜視" width="240">](appearance/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/99d11a8a4259b3f2a84e73c6.webp" alt="來源角度" width="240">](appearance/source-angle.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/51d291d289568952869f3489.webp" alt="立面" width="240">](appearance/elevation.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

正斜視

</td>
<td width="33.33%" align="center">

來源角度

</td>
<td width="33.33%" align="center">

立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/5f7164910cd271c551af3410.webp" alt="背向" width="240">](appearance/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d2f406dc83033c8225cf007a.webp" alt="上視" width="240">](appearance/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/df75125a202ec4ddbd64d865.webp" alt="左側" width="240">](appearance/left.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背向

</td>
<td width="33.33%" align="center">

上視

</td>
<td width="33.33%" align="center">

左側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9f37e339fcd3cad46c8edd6e.webp" alt="右側" width="240">](appearance/right.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

右側

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點擊可看同一視角的原尺寸無損 WebP。[原圖與無損校驗](display/lossless-proof.json) · [縮圖來源紀錄](display/preview-proof.json)。[彩色 3MF](appearance.3mf) · [Blender](appearance.blend)。

[來源、逐面材料與限制](APPEARANCE.md)。原幾何／STL／scene 與數位 QA 不改；原 PNG 可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/ecf14e7616019306d5ed3bf5ffb47d50a89cb9c3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan/appearance)取得，未實體試印；未驗證特定AMS或多色切片器相容。

## 證據與範圍

依正面、背側照片及地上1F／2F平面建立八層量體近似。保留右前入口退縮挑空、寬而弧前緣的雨遮、低層寬窗群與高層較密窗群、端牆雙列窄直窗、背側突出窄翼。官方PDF36頁是B2／B1，未拿來直接當地上足跡；地上退縮依37頁。入口雨遮曲率、柱距及玻璃分格為列印近似；遠端樹遮、未知側面及屋頂設備不臆補。背側低層照片局部遮蔽，未複製正面窗來填滿。

官方文件2023年10月25日，攝影日未載；文件日期不等於拍攝日，無法保證2026全部現況。各頁及URL見 [sources.json](sources.json)。原照片與PDF只留私人核對，不隨公開包散布。

## 前立面逐層處理

- 1F：右側後退玻璃入口，雨遮與階梯，保留真空隙。
- 2F：左側較短窗組、右側長橫窗，不當成均一陣列。
- 3–5F：每列4組寬連窗，移除容易被讀作磚柱的細玻璃中框。
- 6–8F：每列保留6組可辨識窄窗。官方6–8F平面有8個研究室分段，但房間數不是外窗數證據，照片左側受樹遮的2段保持素面，不臆補。
- 最高處僅保留可見2道長短不同橫槽；細分玻璃格不刻製。

原前立面近圖檔保留供歷史核對，不作本頁展示。窗組寬度與比例仍為照片近似，沒有實測。


## 交付檔

- [model.stl](model.stl)：毫米，含底座最長150毫米，各件獨立比例
- [scene.blend](scene.blend)：由交付STL匯入的可編修網格
- [build_model.py](build_model.py) 與 [requirements.txt](requirements.txt)：自行建模參數；python build_model.py
- [render_preview.py](render_preview.py)：實際STL渲染；blender -b -t 2 -P render_preview.py



[原STL射線空隙檢核](portal-ray-proof.json) · [重跑射線程式](check_portal_geometry.py)。直接遍歷原STL三角形，不修補或封截面。

## 列印與QA限制

底座朝下。窗格、拱形框、薄簷與雨遮均有列印粗化，懸挑及入口可能需支撐；拆支撐仍可能傷細件。模型尺度不是實際建築尺寸，勿把各件直接拼成同比例校園。沒有實體試印或Cura／Prusa工具路徑驗證，不保證免支撐或保證可印。

[validation.json](validation.json) 檢原STL水密、正體積、法向與繞序、每邊兩面、vertex link、單連通表面、無分離內腔殼、150毫米限制、重建SHA與Blend幾何一致。[contour-validity-check.json](contour-validity-check.json) 固定0.071毫米偏移，每0.2毫米逐層檢閉合與個別／合成Polygon有效，不修補後算成功。[thin-feature-check.json](thin-feature-check.json) 採canonical fail-closed v3每1毫米0.8毫米opening參考篩檢，不等於全面最小壁厚或切片模擬。

重跑：python validate_model.py；python check_contour_validity.py；python check_thin_features.py。

本頁展示現行外牆連續補色版本；原版審核檔僅適用各自版本。

## 外牆連續補色 v2

[修補前左側](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan/appearance-review-v2/before-left.png) · [修補前背側](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan/appearance-review-v2/before-rear.png) · [幾何、逐面與材質檢核](appearance-review-v2/model-verification.json) · [乾淨重建](appearance-review-v2/clean-rebuild-equality.json)

沿用原磚色 #A56C59、roughness 0.86。只改原中性面的材質索引，不改尺寸、幾何、transform 或任何原已著色面。補色面是合理連續推估，非新增實測證據。七角度圖為實網格渲染，無圖內文字或stamp。第三方照片不收入公開包。原六張 previews 及代表圖選擇不變。

[現行校驗表](SHA256SUMS) · [無損驗證程式](verify_current_webp.py)（加入 `--rebuild` 可在暫存重繪） · [原補色凍結清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecf14e7616019306d5ed3bf5ffb47d50a89cb9c3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan/appearance-freeze.json) · [轉換前 README](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecf14e7616019306d5ed3bf5ffb47d50a89cb9c3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan/README.md)。

[更早的初版補色及原始 QA 快照](https://github.com/hplin50643/taiwan-buildings-3d/tree/3e0978354bb1e03956c8fb375c0ad7b89e9b227f/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-zhishan)。這個快照、上列 v2 凍結與現行驗證各自對應不同版本。
