# 國立成功大學｜成功校區｜56亭（Rotate Truss Pavilion）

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

[<img src="../../../../../docs/display/table-thumbnails/93971761d811cf85cddcd5a2.webp" alt="正面" width="240">](previews/front.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d36947fce89869e3dae1a326.webp" alt="反面" width="240">](previews/rear.webp)<br>反面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/466f1150d0a2498f686d5262.webp" alt="立面" width="240">](previews/elevation.webp)<br>長側立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bd9f4a1b5b34001646fd15d5.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視漸縮屋面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c15a42363d41cea22af769a6.webp" alt="寬端" width="240">](previews/left_oblique.webp)<br>寬高端及屋頂底面

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

**完整可見亭體外觀近似；非測繪、非全校完成。** 2021年建成、2022-11-11揭牌；另用2023-08-07拍攝的官方全景核對，拍攝日不等於2023-08-09上傳日。本包不是2026年現況調查。

[可編輯Blender](scene.blend) · [八材質3MF](model.3mf) · [單色實體STL](model.stl) · [來源](SOURCES.md) · [完整QA](QA.md)


## 這個模型保留什麼
- **單一傾斜平面透明PC頂**，從窄低端升往寬高端；屋面與塑木平台都呈漸縮梯形，不是矩形雙坡涼亭。
- 兩榀翻轉舊三角木桁架，褐木長弦、下方折線、斜腹材及代表性雙板／螺栓；新黑鋼框架與舊木清楚區分。
- 兩列共六根落地柱；高端到中柱及中柱到低端按圖面365／475不等跨比例。兩根大斜撐不是額外柱腳。
- 四邊開放、六組分離小基腳、架高地坪下方真空氣；寬高端居中漸級階梯、低窄端局部斜接片。
- 前長側只有一組近似「56亭」招牌；反面看同組招牌背部，不複製另一組正讀文字。

展示外包尺寸 **228.00 × 81.43 × 146.38 mm**，包含兩端局部收尾；**沒有測量比例或可與其他模型直接拼接的承諾**。8材質、8,894個三角面、1個連通閉殼。

## 顏色、透明與編輯
Blender與3MF保留8個具名材質及逐面分派；PC顯示alpha為112／255。材質透明只是顯示設定，不是實物PC性能，3MF是否顯示alpha取決於軟體。**STL沒有顏色或透明資訊，PC仍是實體封閉薄片，不會因畫面透明變成可穿過的空洞。** 建議先編輯縮尺／拆件與支撐，避免把展示渲染誤當可直接實印結果。

## 實印警告
未使用實際印表機或切片器試印，**不保證免支撐**。raw拓樸0錯誤不代表可印；732個全局0.2mm切層保留13個薄層／23個薄成分警告。局部102實體、63空氣樣本均符合預期，但不是全表面最小厚度證明。1169個向下超45°三角面，包括架高平台、長屋面、樑、木桁架及標牌；需自行規劃支撐與去支撐方式。PC約0.832mm法向薄片、招牌筆畫、螺栓與排水管仍容易折損。

## 重建與檢查
Python依賴見[requirements.txt](requirements.txt)，另需Blender4.3.2或相容版。所有路徑相對此包，不需要原圖或外部字型。

原套件驗證需要固定的預覽檔案清單及原 PNG。從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/國立成功大學/成功校區/buildings/ncku-56-rotate-truss-pavilion" \
  --ref 890dca94c1eb400f9c280ab36e01c262c56120a6 \
  -- sh -ec '
    python build_model.py
    blender -b -t 8 --python-exit-code 1 --python render_model.py
    python qa_model.py
    python check_features.py
    python verify_exchange.py
    blender -b -t 8 --python-exit-code 1 --python verify_scene.py
    blender -b -t 8 --python-exit-code 1 --python verify_render.py
    python rebuild.py --output ../new-clean-rebuild --blender blender --threads 8
    python verify_identity.py
    python verify_package.py
'
```

現行圖像依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)核對。

`rebuild.py`要求全新輸出目錄，核對 4 個核心輸出與 5 張暫存重繪 PNG 的原始校驗碼，不改寫既有 QA；不同Blender／套件版本可能改變渲染或布林輸出。`verify_exchange.py`若跨Python環境，可用`BUILD_PYTHON`指向具建模依賴的Python。`SHA256SUMS`涵蓋此包除校驗檔本身外全部檔案。

來源照片／圖紙不隨包散布。細尺寸、坡度、格網、字形與五金為近似；完整界線見[SOURCES.md](SOURCES.md)。

### 展示圖校驗

現行縮圖使用 WebP，可點圖放大。模型與原驗證報告未改；[本次展示圖校驗](display/manifest.json)及[遷移前的歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/d1ff3b3499b3f2f2bf7f648347a2e5886eba5c04/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/ncku-56-rotate-truss-pavilion)保留原圖、重建與校驗的追溯路徑。
歷史身分檢查中的 README 校驗對應[當時簽入的 README](https://github.com/hplin50643/taiwan-buildings-3d/blob/81c1beabd3bb9cd3d1ef3666745ee5812bebc346/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/ncku-56-rotate-truss-pavilion/README.md)，並非此展示版。

長側立面與寬高端／屋頂底面的原尺寸圖已改用無失真 WebP；其餘三張原尺寸圖仍為 PNG。
