# 南臺科技大學新風雨球場｜2020 早期屋蓋外觀近似

完整新綠色單跨球棚及其場地、直接相關西側看台；不是整座運動園區，也不是2026現況。依2020正式平面、校方完成原照與作者實照建立，不是測繪或施工模型。

- 9榀、18主柱、8縱跨；中間無建築支柱，南北兩端保留真敞口。
- 淺雙坡薄屋面；下方折肩主梁另建，非拱殼。東側折腳豎柵，西側開放斷續看台，不鏡像。
- 北端於新舊棚接界截止，不含舊黃色棚、不補假牆。不含鄰棟、壁畫牆、地下池、後加太陽能板。
- 場地4座籃球場及8組側掛籃架；未建臨時網杆、球網、燈具/電纜、微細接頭、板縫。籃板為開框簡化。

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

[<img src="../../../../../docs/display/table-thumbnails/2450c3109f69f30620939bee.webp" alt="正面" width="240">](previews/front.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d5204380b563ce5d4261d362.webp" alt="背面" width="240">](previews/rear.webp)<br>背面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1e4032016a5bd1823d40b1da.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1e18600f62cde054c4beed74.webp" alt="左斜視" width="240">](previews/left_oblique.webp)<br>左斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/13f5d3e065019fdb5773dbea.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可開啟無失真全尺寸 WebP。

## 檔案
[scene.blend](scene.blend)：可編輯頂點、9材質；[model.3mf](model.3mf)：每三角面材質指派；[model.stl](model.stl)：同一幾何，格式本身不帶色。
`build_model.py` / `render_model.py` / `rebuild.py` 可在乾淨目錄重建；`previews/`五張皆由最終mesh渲染，不是概念合成圖。

## 尺度與限制
展示底板130×250 mm，高約42.85 mm；屋面245×110 mm。用圖面73.5×32.2 m註記協助比例，非精密1:300測量品。高度、坡角、主梁曲率/斷面、看台階數/高程、格柵144片及間距、籃架細節均估值或微型化。主柱保持I形語彙，低段圓形深綠是保護包覆，不宣稱地下基礎。

**需要支撐，尚未實印，不是免支撐或即印保證。** 約103.6 mm中央跨度、棚下梁/籃架懸挑需支撐或另設分件。格柵0.65 mm、標線0.35 mm、屋面垂直厚0.85 mm；全局及局部0.8 mm侵蝕檢查真實記錄薄處失敗，不以拓樸PASS冒充可製造。小尺寸FFF可能遺失格柵/標線，宜放大或按設備重新設計。

## 重建與檢查
```sh
python build_model.py
blender -b -t 4 --python-exit-code 1 --python render_model.py
python qa_model.py
python check_features.py
python verify_exchange.py
blender -b -t 4 --python-exit-code 1 --python verify_scene.py
blender -b -t 4 --python-exit-code 1 --python verify_render.py
python rebuild.py --output /new/empty/path --blender blender
```
需要 requirements.txt、Pillow 與 Blender。重建請使用隔離目錄；暫存 PNG 不放入套件。verify_exchange重建時可設BUILD_PYTHON為具備manifold3d/trimesh的Python。讀QA.md及各JSON，不只看命令退出碼。

現行展示圖已轉換為 WebP，原模型、配色與製造限制不變。原始照片/PDF僅私研究，不包含於本包。模型與程式授權及第三方權利限制見LICENSE。

[現行 SHA-256](SHA256SUMS) · [WebP 與重繪像素](DISPLAY-WEBP.json) · [原始預覽與原 QA](https://github.com/hplin50643/taiwan-buildings-3d/tree/90409976df2c8c9b84a83720d077f06a627caf77/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%8D%97%E8%87%BA%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/stust-covered-sports-court)。重建請在暫存目錄執行，生成的五張 PNG 可用 `python verify_display_webp.py --rebuild-out 路徑` 比對現行 WebP 的 RGBA。
