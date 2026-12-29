# 國立澎湖科技大學｜實驗大樓入口門廊暨前兩層立面段

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

現行模型預覽

</th>
<th width="33.33%" align="center">

現行模型預覽

</th>
<th width="33.33%" align="center">

現行模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7acc2612df4c922d91f09473.webp" alt="正面斜視" width="240">](appearance/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8c6f70ce8eefc2a955df18e1.webp" alt="低視角" width="240">](appearance/source-angle.webp)<br>低視角

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d57f08f5405df4e6f846bde0.webp" alt="正立面" width="240">](appearance/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/03b3f25c68c695cefa4ff9c5.webp" alt="背面（人工截斷）" width="240">](appearance/rear.webp)<br>背面（人工截斷）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d6981936e6499bb9e2d81a3a.webp" alt="俯視（局部）" width="240">](appearance/top.webp)<br>俯視（局部）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fb8231eb2c21d92789637b59.webp" alt="左側" width="240">](appearance/left.webp)<br>左側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/74bc6b23314d03326f23f81b.webp" alt="右側" width="240">](appearance/right.webp)<br>右側

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 現行彩色模型
這是實驗大樓入口門廊暨前兩層立面的局部模型，不是全館。後方、左右與頂端是人工裁切，不代表實景背立面或屋頂。

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend) · [原幾何 STL](model.stl) · [原幾何 Blender](scene.blend)


點縮圖可看無失真大圖。七個視角均由同版彩色模型重新渲染，WebP 大圖與原 PNG 的解碼 RGBA 像素及尺寸相同。[現行檔案校驗](SHA256SUMS) · [圖片校驗與固定版原 PNG](display/preview-proof.json) · [歷史證據與重繪方法](CHECKSUM-SCOPE.md)。

## 來源與建模範圍
- 官方門口近照與1F平面入口前緣兩個圓形柱位交叉核對，做2支主要圓柱；細門窗梃不計主柱。
- 上層2組大玻璃保留中寬側窄的分組；下層分成左玻璃、中央門與右玻璃3組。細分格加粗簡化，不聲稱每條原始窗梃的施工尺寸一致。
- 大型混凝土門廊頂板向前伸，兩柱間與後牆之間是真正開放空隙，不用淺凹面假裝深門廊。中央門洞比相鄰玻璃再向內退。
- 右側輕型雨棚保留挑出深度與下方支承梁；其外觀依拍攝日未知的官方照片，未確認2022整修後尺寸或狀態。小燈具、欄杆、校名字牌、植栽、冷氣與磁磚小縫省略。
- 上方大挑梁後方尚有高層，不能依低角度近照把挑梁當成整棟屋簷。此模型在挑梁處截斷，沒有虛構山牆或完整屋面。
- B1–5F六頁圖均核閱；左曲翼、右前翼、後側教室和5F退縮不同。後側照片下層被樹遮，不能把可見窗列規律填入未知側。
- 導覽頁2018-09-06更新，但照片拍攝日不詳。2022-09-15官方會議記載4/5F屋頂防水工程施工中；未以舊照冒充修後全館現況。

## 尺寸與列印
150 × 78 × 81.6 mm，含底座，單位毫米；各模型独立比例。進深與各部尺寸由照片估計並為列印連接加粗，不是測繪。底座朝下；門廊水平頂板、雨棚、挑梁及門窗上緣需在切片器檢查支撐／橋接。底座與柱、牆及各頂板有實體交疊，不靠零厚接點。

數位QA不等同實體試印、Cura／Prusa工具路徑或最小壁厚保證，不宣稱免支撐。

## 重建
Python 3.12與requirements.txt；Blender 4.3.2。自建基本體和布林運算，未下載第三方mesh。scene.blend為交付STL匯入後的可編修網格。這一段是原單色模型的重建流程，不是現行彩色展示圖的生成流程。

```sh
python build_model.py
blender -b -t 4 -P render_preview.py
python validate_model.py
python check_contour_validity.py
python check_thin_features.py
python check_recess_rays.py
```

## QA
- [validation.json](validation.json)：原STL法向與繞序、每邊兩面、頂點link單環、水密、正體積、單一表面殼、最大150 mm、獨立重建SHA與Blend幾何一致。
- [逐層輪廓](contour-validity-check.json)：z=0.071 mm起每0.2 mm，408層degree2閉合、每個及合成Polygon皆valid，invalid直接失敗。
- [薄件opening](thin-feature-check.json)：相同408層，以0.8 mm參考寬度篩查，最大面積損失0.0466%，無一層超過1%；不是全面壁厚證明。
- [13項原STL射線](recess-ray-check.json)：實際門廊空隙、兩柱、中央門再退縮、上層玻璃、右雨棚、挑梁高差與人工背截面。
- [範圍／特徵核对](scope-feature-check.json) · [來源](sources.json) · [方法及限制](QA.md)


## 本版外觀範圍
僅6面（2194,2199,2200,2209,2212,2213）改為原深框材5，涵蓋前橫梁z=44.5至44.6上唇正/背面及z=44.6頂面3個完整連通共面域。原分類的高度門檻與板近似容差將同一橫梁上端誤套牆磁磚/雨棚板色；原生成器證明完整域均屬此橫梁。官方照片支持前橫梁深框家族，頂及背唇為明示同構件延伸推估，非直接逐面照片色證。兩端融合板/梁域、上方建築梁底與主牆混合域均不改，不切割任何網格。
其餘2284面與8項原材值、geometry、transform、原STL/scene及五張previews保持。原v2階梯49面修正不變，舊QA/影像保留為原版本；原渲染程式可從現行彩色模型重產七張 900 × 800 PNG，另產兩張原配色比較。現行展示用無失真 WebP，原比較與舊版紀錄保留。原照片日期、局部模型、缺失小構件與列印支撐限制全部保留。不聲稱新造完整建築、已試印。來源照片私人保存，不附公開包。[v3 獨立審核](https://github.com/hplin50643/taiwan-buildings-3d/blob/2c8dcd441b3ba2f7c2f0b33007ceb26fa5f7877a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%BE%8E%E6%B9%96%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E9%A6%AC%E5%85%AC%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npu-laboratory-entrance/RAIN-BEAM-INDEPENDENT-QA.json) · [來源審核快照](https://github.com/hplin50643/taiwan-buildings-3d/blob/2c8dcd441b3ba2f7c2f0b33007ceb26fa5f7877a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%BE%8E%E6%B9%96%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E9%A6%AC%E5%85%AC%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npu-laboratory-entrance/RAIN-BEAM-SOURCE-QA.json) · [階梯端面補色沿革](https://github.com/hplin50643/taiwan-buildings-3d/blob/2c8dcd441b3ba2f7c2f0b33007ceb26fa5f7877a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%BE%8E%E6%B9%96%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E9%A6%AC%E5%85%AC%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npu-laboratory-entrance/APPEARANCE.md)。
