# 國立清華大學｜竹師教育學院大樓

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

[<img src="../../../../../docs/display/table-thumbnails/187c4d6a6c1bd0bb68340d53.webp" alt="正面" width="240">](appearance/previews/front.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ef59c8d4105cf7c3bf4630d3.webp" alt="背面（背牆中性、原鋼桁構件有限補色）" width="240">](appearance/previews/rear.webp)<br>背面（背牆中性、原鋼桁構件有限補色）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/013a54f75098d66e79f5e4e9.webp" alt="正立面" width="240">](appearance/previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/f8b852de248f3cc4eb16bd78.webp" alt="頂視" width="240">](appearance/previews/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 本次低白附樓小窗垂直窗頰補色（同構件推估）

僅四扇原離散小窗的左右垂直窗頰延伸既有暖白，共 8 個矩形、16 面。每面全頂點受原窗開口 x=51/60±1.4、y=-59..-58、z=9..12/19..22 限制。窗玻璃背、水平窗台／窗頭均不動，不新增面或材質。

這是同構件連續性推估，不是新增照片實證或 2026 現況核實，不宣稱精確窗框產品或測色。高塔磚灰帶混材整面、院內窗裙混玻璃、低廳磚肋全部保持原樣；原第一肋左側已配兩面亦保留。原 10,606 面／5,103 頂點與面序不變，其餘 10,590 面材質保留。

現行 QA 見 `qa-continuous-walls/`；舊 QA 與來源限制保留。重建 `python appearance/source/build_continuous_walls.py`；交換核驗 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。直接用歷史分類器會回復舊配色。ZIP 不含第三方照片，未做實體試印。


## 6 材質外觀版（2026-10-21）


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nthuchushi-appearance.3mf) · [可編輯場景](appearance/scene.blend)

依官方完工照片配原紅鋼構件、低廳赭磚及銀灰肋屋頂；高塔混合灰帶與長窗不透明裙部未分界，維持中性。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。原單色正面（歷史檔案留存，不作本頁預覽）／原單色背面（歷史檔案留存，不作本頁預覽）


第七批公開外觀近似模型，並非測繪成果。每件獨立比例，150.00 × 140.00 × 112.40mm，最長150mm含底座。全校尚未完成。

## 來源與觀察
[官方建築導覽](https://archives.lib.nthu.edu.tw/history/timeline/doc/20240500.pdf)；2026-10-13檢視來源實際像素。

已實看官方校史 PDF 第6頁：上半完工全景與下半公開院落。2024年5月竣工，2025年10月21日啟用，與1973年教育館為不同建築。保留U形白色院落、右磚色端核、巨型頂部桁架和左側垂直格網、錯層凸窗框、前低廳肋屋頂與直立遮陽片。官方 future 網頁是較早效果圖，紅色門架形式與實拍不同，未拿效果圖當完工外觀。

來源照片僅列連結，不放入成果、不重新發布：
- https://archives.lib.nthu.edu.tw/history/timeline/doc/20240500.pdf#page=6

## 近似與缺口
U翼夾角、深度、層高及前廳相對位置均按照片近似並正交化，不能視為精確平面。格網和桁架減少數量、加粗，透明紅網不重建；窗分格規律化。未見完整背立面採素面，屋頂設備不做；地形、園景、停車與斜坡縮減或省略。照片只有兩個外部視角，不宣稱全館完整還原。

僅公開訪客可見外觀，無室內、地下、敏感設備或安全配置。未下載、擷取或反編譯官方Unity或任何原始3D模型。官方3D場景沒有逐面檢視，不能視為未見部位已獲證實。

## 檔案
- `build_model.py`：可攜參數化來源。
- `model.stl` / `model.obj`：單一連通、封閉實體，單位mm；不預挖內腔。
- `scene.blend`：實際STL的可編輯三角網格與相機，不是BIM或保留布林歷史的場景。
- `previews/front.png`、`rear.png`、`elevation.png`：實際STL預覽，已看像素。正背為顯示方向，不是實測方位。
- `validation.json`：原檔法線、邊與頂點流形、正體積、單一表面、重建及Blend/STL一致等16項通過。
- `check_layers.py` / `layer-check.json`：0.2mm幾何截面與0.8mm XY薄特徵篩查。

## 列印起點與支撐
底座向下，保持150mm尺寸。可從0.4mm噴嘴、0.2mm層高、3道外牆、15–20%填充起始，但不是測試完成的參數。

最上方門架跨距約100mm，下弦水平橋接必須評估大量可移除支撐；細網格拆支撐易折，勿當免支撐件。主要門架柱2.4mm、細格1.1mm、橫桁1.8–2.4mm。前廳肋條1.1mm寬0.9mm高、窗口及凸框下緣亦需檢視懸垂。

薄特徵：已將格網與左端窗凹槽錯開，消除相交產生的0.25mm殘條；562個0.2mm截面閉合，0.8mm XY篩查零警戒。此結果不代表長桁架可免支撐列印。

## 驗證範圍
16項網格驗證通過；原始STL法線與繞向相符，所有邊連接兩面、頂點環流形、單一連通表面且沒有分離內腔殼，正體積、z=0底面與150mm最大尺寸通過。乾淨暫存目錄重建STL的SHA-256相符，Blender幾何與STL一致；驗證不自動修原檔。

0.2mm間距共562個抽樣高度，所有輪廓閉合。端點數值聚合容差0.0001mm；首層0.100013mm以避共面。0.8mm XY形態開運算標示0層超過0.2mm²警戒，最大差異面積0.11665mm²，含義見薄特徵說明。

**未正式切片、未生成G-code、未實體試印。** 抽樣幾何截面不等於刀路、擠出、支撐或橋接驗證，亦不能證明全面三維壁厚或自相交完全不存在。

## 重建
Python 3.12與Blender 4.3.2+；所有程式從本檔目錄讀寫，不依賴製作端絕對路徑。

```sh
python -m pip install -r requirements.txt
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python check_layers.py
```

展示圖取自現行側背補色模型；點圖可開啟原尺寸無失真 WebP。如需重新校驗，先以現行 Blender 腳本在暫存工作副本生成 PNG，再執行 `appearance/source/verify_display.py`（從模型目錄），比對 WebP 的解碼像素。[預覽與歷史校驗紀錄](appearance/display/preview-proof.json)。
