# 國立聯合大學 八甲北大門與中央警衛室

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

正面與已見凹格頂面<br>[<img src="../../../../docs/display/table-thumbnails/7406a009d9d7567a4b6e49bc.webp" alt="正面" width="240">](display/front.webp)

</td>
<td width="33.33%" align="center">

未見背面保守中性<br>[<img src="../../../../docs/display/table-thumbnails/7e1441f02021833b1c9f3c83.webp" alt="背面" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 現版七材質外觀（2026-11-14）


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nuugate-appearance.3mf) · [可編輯場景](appearance/scene.blend) · [原幾何 STL](model.stl) · [現版校驗](PUBLIC-MODEL-SHA256SUMS) · [現版渲染證據](render-proof.json)

依官方 2025 影像登錄灰石門樓、原低磚牆及青綠凹格底／亭帽頂；只配原前窗凹背，未見面中性。圓柱隱面同材質屬有限延伸，空白牌不新增文字。原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何或另一套北門。既有高塔後向上段只有五個原中性三角面改為原石灰色；未改窗背、其他塔面、警衛室或幾何。


依官方正面、背面及俯視外觀照片製作。最長邊150 mm，毫米單位，獨立縮印，非全校同尺度。正面朝-Y。

## 外觀與範圍
弧形格梁頂蓋、右側高直立校名塔、兩端牆、圓柱及中央警衛亭保留。T3為歷史警衛室代碼，現行圖稱北大門；本模型是同底座一個門樓與亭的外觀組合，不宣稱房產登記為單棟，也不另外新增重複北門模型。

官方相簿：https://secretary.nuu.edu.tw/p/132-1003-1091.php?Lang=zh-tw
地圖：https://www.nuu.edu.tw/var/file/0/1000/img/40/437241410.jpg
相簿完整標題「八甲校區北大門 (1)」至「(9)」，其中(1)與(6)取得全圖檢查。照片未隨包重製。

## 估計與限制
弧度、壁厚、門亭比例及門窗為照片估計。頂蓋凹格按俯視外觀做實心薄底與凸肋，並不表示內部構造測量。標牌為空白浮雕；室內、設備、車輛、柵欄和號誌排除。相簿年代不等於2026現況。

## 列印與驗證
底座平放。門樓兩個約35–40 mm通道上方需要支撐，先檢查支撐可移除性；柱直徑3.4 mm、格梁寬1.7 mm、頂蓋底1.5 mm。建議0.4 mm噴嘴、0.16–0.20 mm層高。單一封閉連通實體，無封閉內腔；未做切片或實體試印。

[原建模程式](build_model.py)與[原幾何驗證](validation.json)仍保留。[原單色模型、校驗及證據](https://github.com/hplin50643/taiwan-buildings-3d/blob/d817bd14a21ad7e9ae6e9014f19e1cc8ce51d576/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/bajia-t3-north-gate-guardhouse/SHA256SUMS)及[原外觀階段](https://github.com/hplin50643/taiwan-buildings-3d/blob/aedc01f56772525b942a46a0cf63eee23adee46e/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/bajia-t3-north-gate-guardhouse/appearance/SHA256SUMS)留在不可變版本，不作現版展示；最新外觀可由[獨立重建 ZIP](appearance/rebuild-source.zip)離線重建。現版前後圖均按原相機；未見背牆窗面仍中性。

## 實際模型尺寸
150.0 × 64.0 × 59.3 mm（X × Y × Z，含底座）。
