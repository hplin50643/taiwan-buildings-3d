# 國立清華大學壬戌亭

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="100%" align="center"></th>
</tr>
</thead>
<tbody>
<tr>
<td width="100%" align="center">

[<img src="display/front-640.webp" alt="實際網格斜視" width="240">](previews/front.webp)

</td>
</tr>
<tr>
<td width="100%" align="center">

實際網格斜視

</td>
</tr>
</tbody>
</table>


**2016官方照片所見單柱倒傘亭主體簡化近似**：圓平台、柱周圓凳、中央白柱、向上擴展的曲面傘狀屋蓋與灰色周緣。位於電資館與昆明湖之間；不是梅亭、奕亭、月涵亭、成功湖八角亭或昱寧島亭。

## 來源邊界
- 四張官方4000×3000圖均已目視。圖印與EXIF標2016-08-23，**不宣稱已核對2026現況**。兩張全景為同方向遠近，另外兩張僅柱嵌片，沒有全向測繪。
- 下表面從柱頸彎曲擴展至外緣，以多段曲面近似；不是一直線圓錐。精確曲率、分瓣數、厚度均未知。
- **頂面未見**。模型上面僅以下表面偏移厚度並封閉中心，材質用中性灰；不是已證實的屋頂坡度、防水層或實際排水。沒有自行加入排水孔或管。
- 背向曲面/柱採旋轉規律化推估；柱嵌片用兩個相對深色空白矩形近似，角度與書法不復原。
- 圓凳下面支塊可見，但配置不完整，簡化中央連接支承不是實際支塊數。底部厚度、圓台半徑都為近似，不是地下基礎證據。
- 不建照片周邊椅子、樹木、地形、湖岸、字體與天候污漬。來源照片不收入公開包。
- **無實測尺寸**。模型約137×137×95mm為設計尺寸，不代表確定縮尺；顏色未校正。

## 檔案
model.3mf六種逐面材質，model.stl為相同單色三角面，scene.blend含可見實網格與隱藏可編輯構件。Python生成/驗證腳本、6個實網格渲染視角與來源說明隨包附上。

**未實體試印。** 曲面傘蓋底側與圓凳下方懸垂需要切片器支撐/方向評估；水密不代表免支撐、強度或最小壁厚認證。

## 現行展示圖校驗

點斜視縮圖可開無失真原尺寸 WebP。[展示校驗清單](display/preview-proof.json) 記錄現行檔案與解碼像素 SHA-256。[原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/38bb90fa2393d84e665f1f9f97c05bb5bbf8063b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-renxu-pavilion/previews/front.png) 與[固定快照的 QA](https://github.com/hplin50643/taiwan-buildings-3d/blob/38bb90fa2393d84e665f1f9f97c05bb5bbf8063b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-renxu-pavilion/SOURCE-VISUAL-QA.json) 僅對應原圖與原交付。其餘五個原尺寸視角現為等像素、無失真的 WebP，模型不變：[逐圖校驗](display/lossless-proof.json)；[完整舊套件](https://github.com/hplin50643/taiwan-buildings-3d/tree/6a32396f1d60b8cd8aed596cc224a3369a9ff931/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-renxu-pavilion)保有替換前的 PNG。

[正立面](previews/front_elevation.webp) · [背面](previews/rear.webp) · [左側](previews/left_end.webp) · [俯視](previews/top.webp) · [入口細部](previews/entry_detail.webp)

驗證現行檔案：`sha256sum -c SHA256SUMS`、`python verify_display.py` 與 `python verify_lossless_webp.py`。要核對重繪，可在暫存模型副本執行 `blender -b -t 4 --python-exit-code 1 --python render_model.py`，再於現行目錄執行 `python verify_display.py /暫存模型目錄`。也執行 `python verify_lossless_webp.py /暫存模型目錄` 驗證其他五個視角。此暫存 PNG 不提交。
