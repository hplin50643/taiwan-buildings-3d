# 國立成功大學・光復校區小西門（靖波門）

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

[<img src="../../../../../docs/display/table-thumbnails/5d9af0e1b57c35569f30865d.webp" alt="正面斜視" width="240">](previews/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/03386174fe073083a6632189.webp" alt="背面斜視" width="240">](previews/rear.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/194f26026d22e56cc133a698.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/084d5b69fe42b84e6625691b.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/36a9dfe4d12d0484b576aafe.webp" alt="左側斜視" width="240">](previews/left_oblique.webp)<br>左側斜視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

遷建後完整門樓的**照片比例近似外觀模型**：拱形通道基座、上層中央門樓、單簷歇山主屋頂、兩側後退單坡附屋與前平台。非實測、非現況調查、非古蹟修復模型。

## 檔案
- [可編輯彩色 Blender](scene.blend)／[彩色 3MF](model.3mf)／[單色 STL](model.stl)
- [Python 產生器](build_model.py)、[實際網格渲染器](render_model.py)、[來源](SOURCES.md)、[QA](QA.md)。
- 五張預覽均渲染自交付3MF原三角面，非生成式圖片；Blender只有一個模型網格，保留5種可編輯材質，無外部貼圖。3MF顏色是顯示材質，不是多色列印機噴頭配置。

## 不對稱與簡化
負Y為道路側，一門二窗；正Y為校園側連續磚牆。附屋向校園側後退，前方保留露台。上層與基座遷移時轉向不同，不拿舊址照片推補對稱。門窗及花格是有背淺凹、脊飾合併加厚；細燕尾、磚瓦數與刻字不重建。獨立展示底板不代表現地鋪面。

## 重建與列印提醒
Python 依賴見 [requirements.txt](requirements.txt)，以 Blender 4.3.2 保持原環境。`verify_package.py` 讀取固定發布版本中仍以 PNG 保存的視角，以 SHA-256 核對交付檔和原報告。從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/國立成功大學/光復校區/buildings/ncku-minor-west-gate" \
  --ref 890dca94c1eb400f9c280ab36e01c262c56120a6 \
  -- python -B verify_package.py
```

原重建流程在同一暫存副本執行 `python build_model.py`、`python qa_model.py`、`python check_features.py`、`python check_architecture.py` 與 `blender -b --threads 4 --python-exit-code 1 --python render_model.py`。`verify_scene.py`、`verify_render.py` 與 `verify_exchange.py` 分別核對場景、原渲染及 lib3mf 交換。現行圖像可依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)核對。

尺寸約108 ×63.5 ×108.2 mm，是展示模型正規化大小。網格封閉不等於可無支撐列印；拱洞、簷口、托架及附屋底托有懸垂。薄端測試保留失敗，需切片、支撐、方向與材料評估。**尚未實際列印，不承諾0.8mm全面通過或免支撐。**

[展示圖與重繪校驗](display/README.md)。點選縮圖可查看已核對的原尺寸影像。

正面斜視與頂視的原尺寸圖改用無失真 WebP；其餘三張原尺寸圖仍為 PNG。
