# 海洋大學夢泉（2018可見版本）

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

[<img src="../../../../../docs/display/table-thumbnails/6dad4ee7c26aa1577c8929b7.webp" alt="同一交付mesh的前斜視：四向四高圓柱臂、頂鼓管束與完整環槽" width="240">](previews/front.webp)<br>前斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8343481bc1b20ec6438c748c.webp" alt="反斜視" width="240">](previews/rear.webp)<br>反斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/3b2b8b3665b0f84afdae7f32.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e2a9b6433a585dbb297e42cf.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fb6884a6e1df54e0ee77f66c.webp" alt="另一側斜視" width="240">](previews/left_oblique.webp)<br>另一側斜視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

**國立臺灣海洋大學｜祥豐校區｜完整夢泉噴泉地標外觀近似。** 包含中央雕塑、七級圓階及完整環形圓池；不是夢泉商場建築，也不是整個夢泉廣場。


## 保留的主要構成

- 一支粗直立圓柱及較寬厚頂鼓，鼓底環形懸挑保留。
- **四個方向、四個不同高度的水平圓柱臂**；最高與第三高相對，次高與最低相對。端面封閉，不是敞口排水管，也不是兩層等高十字。
- 三維**半球形放射細管束**；不是實心球、平面扇或單尖錐。
- **頂部較高圓台＋下方六圈逐級擴大環階，共七級**。棕褐色依2018濕階近似，沒有混入2013舊乾灰基座。
- 外圍完整閉合淺圓池；中央階座與池壁之間保留真實360度環形空槽，**不以實心圓盤或透明塊填平水域**。動態水流與水面省略。

## 尺度、年代與近似限制

模型約**180×180×161.50mm**，輸出單位為毫米，但**不是經量測的實物比例尺**。所有尺寸、臂長、各高度與環階厚度均由照片估值，模型座標不宣稱地理方向。

主據四張具EXIF的2018-07-28實拍，2013反側照片只補主柱與四臂，2025官方手冊補身份及不同側形體。**2018是照片版本年，不是建造年；2025手冊建檔日期也不是攝影日期。** 不宣稱2026現況測繪。[來源與沿革](SOURCES.md)。

頂部以**37根、1.1mm直徑加厚實心桿**表現噴管外輪廓；根數、孔徑、角度及接頭未能精確核實。鼓頂不可見內深未知，採簡化平頂，**未猜造深碗或內部機構**。池底深度／斷面、照片濕乾色差同屬近似。沒有額外基地底板；不附廣場、餐廳、牌架、樹木與動態水。

## 編輯、材質及列印

Blend及3MF保留**5種逐面材質**；STL不含顏色。交付是融合單閉殼，可編輯頂點、面材質及重建程式參數，**不是已拆件可動裝配**。材質沒有來源照片貼圖，原照片／PDF／HTML／裁圖均不公開。

**未實印，不保證免支撐。** 四臂、鼓底及斜噴管有大懸挑與細長件，需依材料、縮放、擺向與切片器設計支撐。全局切層保留尖端薄層警告，局部所有小切塊亦計入，不因水密而稱通過列印認證。[QA詳情](QA.md)。

## 交付與五視圖

| 檔案 | 用途 |
|---|---|
| `model.stl` | 無色毫米網格 |
| `model.3mf` | 相同幾何、5種逐面材質 |
| `scene.blend` | 可編輯網格、材質、相機及燈光 |
| `build_model.py`、`render_model.py` | 參數生成及五張實際mesh渲染 |
| `mesh.json`、`palette.json` | 幾何與逐面材質對照 |
| `qa_model.py`、`check_features.py`、`verify_*.py` | 原始拓樸、切層、局部實體／空氣、格式與場景往返 |
| `rebuild.py` | 隔離重建核心四檔與五張無損 WebP，核對核心檔位元組及預覽像素 |
| `QA.md`、`qa/`、`qa-*.json` | 數值結果、警告及綁hash來源終審 |
| `SOURCES.md`、`sources.json`、`SHA256SUMS` | 來源、版本限制及完整校驗 |

[前斜視](previews/front.webp) · [反斜視](previews/rear.webp) · [正立面](previews/elevation.webp) · [俯視](previews/top.webp) · [另一側斜視](previews/left_oblique.webp)


五圖由同一交付網格渲染，不是來源照片、AI概念圖或實印成果。

## 重建與驗證

依賴版本見`requirements.txt`，Blender須另行安裝。同環境、CPU與固定seed下可重建：

```bash
blender -b -t 8 --python-exit-code 1 --python verify_render.py
python rebuild.py --output ../independent-rebuild-new --blender blender --threads 8
python verify_package.py
```

兩個驗證工具不改動現行模型包；`rebuild.py` 要求不存在的新目錄。PNG 中間檔只在暫存產生，與原尺寸無損 WebP 比對解碼像素。需要另做幾何檢測時，請在副本執行 `qa_model.py`、`check_features.py`、`verify_exchange.py` 與 `verify_scene.py`，而非覆寫本包 QA。變更幾何／材質後須重建五圖與QA，不能沿用舊hash審查。模型授權見`LICENSE`，不移轉第三方素材權利。

[五張原尺寸 WebP 校驗](qa/preview-webp.json) · [原始 PNG 與該次發布紀錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/69fb3d7e2a20128f25897d219e31d1eb9d36ded2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E6%B5%B7%E6%B4%8B%E5%A4%A7%E5%AD%B8/%E7%A5%A5%E8%B1%90%E6%A0%A1%E5%8D%80/buildings/ntou-dream-fountain-2018)。
