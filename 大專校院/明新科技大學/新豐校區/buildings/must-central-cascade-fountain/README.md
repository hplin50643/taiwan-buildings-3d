# 明新科技大學中正堂、鴻超樓前噴水池

完整單座固定校園景觀物的照片比例外觀近似；**不是僅中央圓臺片段，也不是實測工程模型**。四級同心暖石溢流圓臺（頂級較高）、完整黑灰環池/寬池緣、淺色內帶與窄低鋪面；水、噴嘴和水下機構省略。

- `scene.blend`：可編輯實體網格與 9 個材質，可改幾何/顏色；無貼入官方圖。
- `model.3mf`：同一網格、逐三角形材質指定，9 色；以 lib3mf strict 實讀與材料實改存讀驗證。
- `model.stl`：相同三角形形狀；STL 本身無顏色。
- `previews/`：五張由上述實際網格渲染的完整不裁切視圖，非概念圖。
- 200 × 200 × 17.5 mm 為**展示模型尺寸**，並非建築真尺寸或精確縮尺。

## 模型預覽

點擊縮圖可開啟 1200 × 1200 的無失真 WebP。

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

[<img src="../../../../../docs/display/table-thumbnails/87cd318e1a91c13c6533a0d6.webp" alt="正面" width="240">](previews/front.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a196c67a85a3374377944022.webp" alt="背面" width="240">](previews/rear.webp)<br>背面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1528cfdd65fc486be2d6067a.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4eb4985c4ec2bbe439368492.webp" alt="左斜視" width="240">](previews/left_oblique.webp)<br>左斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/451ebc62a9d83c8af6adc9f3.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 重要範圍
中央四級石面使用簡化分條材質，無逐塊石數承諾。動態水全部省略；中央最上平面及水面下水平封底為模型封閉展示處理，**不是測繪池底/真實池深/基礎/噴嘴復原**。仍保留外圈至中央的開放環槽負空間，沒有把池面填成高臺。顏色受光線影響；未知水下設施、周圍校舍與環境人物均不造。

採作者報稱 2026-04-22 現地影片（2026-04-24 發表）及拍攝日未知的官方照片一致外觀；始建/改造年份未知。來源詳 `SOURCES.md`/`sources.json`。

## 重建與驗證
Python 依賴見 `requirements.txt`，另需 Blender 4.3.2+。若 lib3mf 安裝在另一個 Python 環境，加上 `--exchange-python /path/to/python-with-lib3mf`。

```sh
sha256sum -c SHA256SUMS
python verify_webp_previews.py
python run_all_checks.py --rebuild-dir /new/empty/directory --blender blender
```

重建只在新目錄生成中間 PNG，核對原圖編碼摘要與現行 WebP 的解碼像素，不寫回交付資料夾。拓樸、切片和局部探針報告並不等於已實印、全面最小壁厚或免支撐認證。詳 `QA.md`。
