# 國立清華大學成功湖八角亭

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

[<img src="display/front-640.webp" alt="模型正面斜視" width="240">](previews/front.webp)

</td>
</tr>
<tr>
<td width="100%" align="center">

模型正面斜視

</td>
</tr>
</tbody>
</table>


**官方照片引導的完整簡化開放亭主體，不是全細節測繪復原。** 單層八角攢尖綠頂、深色細柱、兩層白環梁、灰色平台及湖側白欄。不是梅亭／機亭、奕亭、寄梅亭或2023昱寧島涼亭。

## 證據與限制
- 已實看官方2026校史展現況/舊照與官方校友刊圖七。2026為展覽年份，並非已查證拍攝日。
- **無實測尺寸**，模型約126×126×116mm，只是設計尺寸，不代表已知比例尺。
- 規則八邊形、八柱重複、背面屋頂對稱及隱藏環梁是明示規律化推估；原圖看不到所有背側構造。曲面屋頂不是直線八角錐，曲率、厚度、瓦壟均為簡化。
- 只建湖側三段白欄，其餘欄與陸側入口未充分看清，**刻意省略；模型空白處不是宣稱真實入口**。桌椅、題字、接頭、精確瓦片、排水件、地形與湖岸均省略。
- 深灰平台和八角外形近似；下方淺灰支撐是作者連接底，並非真實地基。白梁支承與細柱截面依照片簡化，未考證材料與榫接。
- 顏色為未校色照片估色。來源原圖只私人參考，不隨公開包分發。

## 檔案
- model.3mf：六種逐面材質色，不是多色列印機噴頭配置。
- model.stl：同一主網格，格式本身沒有顏色。
- scene.blend：可見統一網格與隱藏可編輯原始構件。
- build_model.py、render_model.py、validate_model.py、verify_scene.py：可重建與檢查。
- [來源](SOURCES.md)、[重建](REBUILD.md)、[品質限制](QA.md)。

預覽都從實際交付網格渲染。數位網格水密不等於可直接列印；未實際試印。曲面簷底、細柱與欄、懸空梁需支撐/方向與壁厚檢查。

## 現行展示圖校驗

點斜視縮圖可開無失真原尺寸 WebP。[展示校驗清單](display/preview-proof.json) 記錄現行檔案與解碼像素 SHA-256。[原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/92f820d35504294a6c53e96a27a9cea7d2aacea4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-success-lake-octagonal-pavilion/previews/front.png) 與[固定快照的 QA](https://github.com/hplin50643/taiwan-buildings-3d/blob/92f820d35504294a6c53e96a27a9cea7d2aacea4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-success-lake-octagonal-pavilion/SOURCE-VISUAL-QA.json) 僅對應原圖與當時的模型交付；舊 QA 不校驗現行 README。其餘五個原尺寸視角已改為等像素的無失真 WebP，模型不變。[逐圖校驗](display/lossless-proof.json)；[原 PNG 套件快照](https://github.com/hplin50643/taiwan-buildings-3d/tree/ce8fe402b601596cf0074ab913e093f3c7d2c511/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-success-lake-octagonal-pavilion)。

[正立面](previews/front_elevation.webp) · [背面](previews/rear.webp) · [左側](previews/left_end.webp) · [俯視](previews/top.webp) · [入口細部](previews/entry_detail.webp)

驗證現行檔案：`sha256sum -c SHA256SUMS`、`python verify_display.py` 與 `python verify_lossless_webp.py`。要核對重繪，可在暫存模型副本執行 `blender -b -t 4 --python-exit-code 1 --python render_model.py`，再於現行目錄執行 `python verify_display.py /暫存模型目錄`。再用 `python verify_lossless_webp.py /暫存模型目錄` 驗證其他五個視角。此暫存 PNG 不提交。
