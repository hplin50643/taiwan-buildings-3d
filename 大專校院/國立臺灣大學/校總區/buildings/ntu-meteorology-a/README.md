# 臺大氣象 A 館｜既有模型局部材色示意

> **目前色版（2026-11-18 模型）**：本次只改 2 個原三角面的材質；現版共 1,988 面。面數以模型實際指派為準（材質索引／面數：0: 2013 visible cream brick family = 44、1: Existing restrained brown-gray window members = 216、2: Actual opening backing shadow = 253、3: Visible narrow reddish brown coping = 30、4: Documented canopy and exposed stair concrete = 80、5: UNVERIFIED mixed plinth wall rear roof neutral = 1,365）。舊統計及舊 QA 為前版歷史，不能作為現版驗證。現版檔案核對請用 [PUBLIC-MODEL-SHA256SUMS](PUBLIC-MODEL-SHA256SUMS)。


十張圖對應上列既有局部材色模型。點縮圖可開啟 1200 × 900 無損 WebP；細部圖刻意局部取景。圖中無標注，材質顏色是建模示意，不是現況照片。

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

[<img src="display/preview-640.webp" alt="正前斜視" width="240">](display/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="後方斜視" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

正前斜視

</td>
<td width="33.33%" align="center">

後方斜視

</td>
<td width="33.33%" align="center">

正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/back-640.webp" alt="背面" width="240">](display/back.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/west-640.webp" alt="西側" width="240">](display/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/east-640.webp" alt="東側" width="240">](display/east.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背面

</td>
<td width="33.33%" align="center">

西側

</td>
<td width="33.33%" align="center">

東側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/top-640.webp" alt="頂視" width="240">](display/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="入口細部" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="立面細部" width="240">](display/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂視

</td>
<td width="33.33%" align="center">

入口細部

</td>
<td width="33.33%" align="center">

立面細部

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋面細部" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

屋面細部

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>


## 材色範圍

**大面磚牆未分色；僅階頭／帽帶／既有窗構件有據色族。屋面、細節與全館完整材色未完成。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。這是局部包，不計作全面補色完成。

這是同一 `ntu-meteorology-a` 原項目的材質更新（same-item、count_delta=0），**原 1988 個三角面、頂點及 STL／OBJ／build_model.py 位元組均保留**。不新增、切分或改造幾何，不增加模型套數。

採洪致文公開攝影頁 2013-10-05 兩張外觀照片的近似色族：獨立上階梯頭前面暖米磚、既有窄帽邊紅褐色、實際凹窗暗影、原有梃構件灰褐色及局部水泥雨庇／階梯灰。HEX 僅展示近似，並非校準色票、現況測繪或 2026 全館保證。第三張來源為第二張相同位元組，不算另一獨立色證。

**原面拓撲限制：照片上的赭色外拱圈未被原模型獨立建出，不能在大牆三角面塗假拱圈。** 主前、右及左翼連續大牆為避免三角色楔，整個平面保持中性（包含跨未建深色基座的原面）；未證背面／西側、整片水平屋面與露臺保持中性。照片設備、空調、欄杆、管線、植栽、污漬及相鄰 B/C 館均不新建。原窄帽帶只是粗化色族，不聲稱實際磚縫或精確寬度。

## 使用與重建

[彩色 3MF](appearance.3mf) · [單色 STL](model.stl) · [Blender 場景](scene.blend) · [校驗範圍](CHECKSUM-SCOPE.md)

- `scene.blend` 為實際多材質場景；`appearance.3mf` 使用基本材質標籤；`color-mesh.npz`、`palette.json` 及 `appearance-materials.json` 為相同原三角面分色資料。
- `model.stl` 本身不含顏色；原 OBJ 與原建模程式未改。`ORIGINAL-MONOCHROME-README.md`、原 `previews/` 及原單色檔案保留作歷程，不是新色版 QA。
- 現行材色以 SHA 鎖定的 `rebuild_canopy_end.py` 和現有基準重建，詳見下節。原 `colorize_model.py`／`export_appearance.py` 是材色歷史流程，不可單獨用於重建現版；原幾何仍由 `build_model.py` 重建。
- 以 Blender 4.3.2 在獨立資料夾開啟現行模型，執行 `blender -b --python-exit-code 1 --python render_canopy_end.py` 重渲染。PNG 僅是暫存輸出；用 `python verify_display.py <重繪資料夾>` 核對像素，並以 `verify_color_scene.py` 重新開啟檢查。
- 六種材質標籤**不是已配置或測試的四色列印工作**；本模型**未實際列印**，原幾何簡化與細件可列印性限制仍適用。

## 來源與權利

外觀來源為洪致文公開攝影文章（2013-10-05，`COLOR-SOURCE-REGISTER.json` 列出來源與版本）。未確認 CC 或其他照片再散布授權；照片只作私人參照，不隨模型公開、不貼圖、不保證商用。色材及原創渲染不代表取得照片權利；原模型原有授權範圍保持，不擴張至來源照片。

正式來源 GO、獨立來源審核、原包 SHA、逐面幾何與場景驗證、十視角渲染 QA 皆分開記錄；程式驗證不取代實景對位及人工視覺檢查。未核面保持中性，是明示限制而非完整上色宣稱。


## 2026-11-18 有限右雨棚端更新

僅原面 1372/1373 由中性 5 改既有混凝土 4，其餘 1986 面與幾何不動。原 2026-11-18 發布說明另存於固定歷史版本；本次展示格式更新未更動上述模型。仍是局部材色示意、未試印，非全館完成。來源本次圖與歷史 SHA 不同，依本次實照有限同構件推論，詳 [CANOPY-END-CONTINUITY.md](CANOPY-END-CONTINUITY.md)。新重建入口為 SHA 鎖定 `rebuild_canopy_end.py`；原流程單獨執行會回到舊分色。
