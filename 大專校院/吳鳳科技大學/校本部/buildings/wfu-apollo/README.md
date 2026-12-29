# 吳鳳科技大學｜APOLLO 航太車輛館

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d959e97dc9f898f16f885254.webp" alt="主館斜視（已見長立面一側）" width="240">](previews/v1/front.webp)<br>主館斜視（已見長立面一側）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b25047f4348816fdd066a563.webp" alt="另一側斜視與短端" width="240">](previews/v1/rear.webp)<br>另一側斜視與短端

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bf84a0bb9e7240fa9c9a74b5.webp" alt="已見長立面正視" width="240">](previews/v1/long-front.webp)<br>已見長立面正視

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a431c7ac7ba5d718af9af94d.webp" alt="短端正視" width="240">](previews/v1/end.webp)<br>短端正視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/befb5cc6be09dfcccb6ccbc7.webp" alt="俯視" width="240">](previews/v1/top.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看同一份已發布模型的原尺寸 WebP。視圖的 front／rear 為模型工作方向，不表示地理方位。 [圖片來源校驗](display-v1/render-proof.json) · [展示交付校驗](display-v1/DELIVERY-MANIFEST.json)

2021 年 10 月啟用主館的低細節外觀代表模型。以 2023／2024 年官方簡介照片為外觀時期，2025 年 10 月平面圖核對主館平面與跨距；不宣稱為 2026 年即時現況。本件固定候選已完成來源與獨立數位覆核，詳見[覆核摘要](../../../inventory/qa/wfu-apollo-review.md)；吳鳳原已收錄生有樓，本件也不代表全校完成。


[STL](models/v1/model.stl) · [Blender 原始場景](models/v1/scene.blend) · [生成器](source/build_model.py) · [參數](parameters.json) · [來源與限制](SOURCE-CREDITS.md) · [驗證說明](qa/README.md)

總外包 **190 × 88 × 40.19 mm**，含 **3 mm** 一體底座；主館牆體平面 **180 × 77.92 mm**。長寬依官方圖面約 **60.50 × 26.19 m** 換算為獨立展示尺寸，約 1:336 的平面縮放。外部簷高 **10 m**、脊高 **12.5 m** 均為照片比例估算／建模假設，並非測繪值；不能因此將本件視為整體精確 1:N 模型。官方 **11 m 是室內挑高**，未用作精確外部屋脊高度。

保留長向屋脊、低坡雙坡屋頂、封閉短端山牆與連續長簷。主館採實心量體，窗與門為淺凹表示，沒有室內大跨空腔。已見長立面的十組上窗以約 6 m 跨距作節奏估計，兩組低窗與一處門的尺寸、位置也經簡化；不是逐窗實測。其餘立面採中性封閉處理，不代表實際無窗。沒有把已見窗列鏡射到未確認背面。略去未確認小型後側附屬物、雨棚、設備、招牌、波紋板、車輛與周邊建築。

長簷外挑 0.8 mm、下緣升高 0.8 mm；窗凹 0.65 mm、門凹 0.8 mm，頂部均以 45 度斜面簡化，以降低水平懸挑。預覽的配色只供辨識，STL 不含色彩。底座與實心內部是製造簡化。

## 重現與列印

Python 3.13 下安裝 [requirements.txt](requirements.txt)。原始渲染的重現 QA 要讀取交付 PNG，請從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/吳鳳科技大學/校本部/buildings/wfu-apollo" \
  --ref 890dca94c1eb400f9c280ab36e01c262c56120a6 \
  -- sh -ec '
    python source/build_model.py --output-dir historical-rebuild
    python source/render_preview.py
    python qa/verify_reproducibility.py
    python qa/independent_geometry_qa.py models/v1/model.stl --json historical-qa-report.json --negative-controls
'
```

生成器不需要參考照片或 PDF；原創幾何、參數與材質均在套件中。預覽程式也可由 Blender 5.2.2 執行 `blender -b --python source/render_preview.py`，在上述暫存副本更新重建場景與五張原格式預覽。實測環境見 [toolchain.json](toolchain.json)。

以底座平面貼床、Z 軸向上列印。190 × 88 mm 未計 brim、skirt 與印床邊界。幾何及逐層支撐分析見 QA；**尚未以實體機器試印，沒有機器設定的實際切片 G-code 驗證**。0.4 mm 噴嘴、0.2 mm 層高僅為數位評估基準，仍須自行檢查首層、支撐、材料、冷卻及縮放後的細節。淺凹與脊線可因切片線寬消失；模型沒有宣稱任意縮放都可印。不要將截層抽查或網格通過當作試印成功。

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%90%B3%E9%B3%B3%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wfu-apollo/README.md)。
