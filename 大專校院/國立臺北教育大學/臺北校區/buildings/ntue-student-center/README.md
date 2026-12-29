# 北教大學生活動中心｜左上入口柱側返同材質延續

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%">

前斜視

</th>
<th width="33.33%">

後斜視

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/5e420f090710428d30f391ac-640.webp" alt="前斜視" width="240">](preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="後斜視" width="240">](rear.webp)

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](front.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](back.webp)

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](west.webp)

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](east.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂視" width="240">](top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="左前柱與樓板" width="240">](entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="完整柱面" width="240">](facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="中性屋檐" width="240">](roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

縮圖由現行八面局部補色模型產生，點擊可看原尺寸 WebP。[預覽來源與校驗](display/preview-proof.json)。

## 本次左上入口柱完整露出側返延色

只將左上原奶白柱的3個完整露出側返矩形、6個原三角，延用原材料0（#D1D0C5）。原正前2色面820/823全部保留，現8奶白面、3676中性未知面；不是全棟外觀配色完成。3684原三角、原點表、面序、STL字節與座標不變，沿用原150mm示意尺寸而非測量。一個既有模型，同項 count_delta=0。

原柱為x−31.6…−28.4、y−56…−52的方柱近似；只取兩樓板之間z21.3…34。左側露出y−56…−55.5深0.5mm、內側深4mm，後側x−28.5…−28.4露出0.1mm。原主牆與柱Boolean接觸埋入區不補造、不移牆，不將x−28.5/y−55.5牆面塗白。每域全部三頂點、四角、完整共面連通與解析面積核對，非形心篩選；總解析58.4200000000、原網格58.4200083542mm²差為原float32。後0.1mm窄露面經新增內側的連續共邊連到同柱，不是直接鄰原白前面。頂底、樓板、柱下段與其他構件不變；照片柱造型與原方柱近似的差異保留，不因補色追認幾何。

親看官方校園防救計畫 https://general.ntue.edu.tw/var/file/44/1044/img/606570806.pdf 第52、53頁的正面／側面外觀照，擷取影像雜湊與原來源登記一致；第53頁平面圖不作顏色證據。可見同左上柱奶白表皮，陰內側與窄背面明示同柱同材推論，不稱背照證實。文件2023-10-25與PDF元資料2023-10-26不是拍攝日，不保證2026現況。原名義色族非校準材質；原PDF與照片私人保留、不入包、不公開、不作紋理。

下柱灰石基腳、右柱紅牌與電梯重疊、弧簷灰/白帶、磚陽臺、玻璃代理等混材域均維持中性HOLD，不擴白。原版 QA、來源與舊版校驗表保留，舊兩面數字不適用於現行模型。本輪只做外觀延續；原94採樣層、最大0.8mm開運算損失0.0009130592734792984、零超1%層的工程記錄保持原限制，不是薄壁或耗材驗證，未切片、支撐／實印測試。

新 qa-continuous-column 含獨立域二審／輸出補核、材料幾何保護、strict3MF零警告及編輯往返、Blender材質與點編輯存檔重開、重渲染精確、ZIP孤立重建及10圖親看。重建 python continuous-column-source/build_continuous.py，交換verify_exchange.py，Blender 執行 render_continuous.py，再執行 strip_previews.py。原 PNG 的位元組驗證請用下方固定版本的命令。原色盤名稱保留字節，其front描述是舊標籤，本次範圍以新說明和域檔為準。

## 模型檔案與歷史

[原 STL](model.stl) · [逐面材色 3MF](appearance.3mf) · [Blender](scene.blend) · [現行校驗表](CONTINUATION-SHA256SUMS) · [補色驗證](qa-continuous-column/independent-output-supplement.json)。

現行場景僅同步材質指派對應的來源網格雜湊和範圍標記，其他原屬性、材質定義與幾何不變。沒有原始公開 OBJ；重建生成的 OBJ 不當成原件。原照片不公開或作貼圖，不推定商用。

[此次轉換前的說明及限制](https://github.com/hplin50643/taiwan-buildings-3d/blob/bc0c71c33c20692dc98a0ed9488f4612c48d0689/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-student-center/README.md) · [原兩面版說明與對應原圖](https://github.com/hplin50643/taiwan-buildings-3d/blob/bea5b8ce9099426e807562ca50a7237d5067f045/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-student-center/README.zh-TW.md) · [原兩面版校驗表](https://github.com/hplin50643/taiwan-buildings-3d/blob/bea5b8ce9099426e807562ca50a7237d5067f045/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-student-center/SHA256SUMS)。

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-student-center/README.md)。

## 固定版本的 PNG 渲染校驗

從儲存庫根目錄執行。歷史 QA 在暫存副本中還原已交付的 PNG，再比對原腳本指定的位元組。
現行 WebP 另以套件發布清單核對。

```sh
python3 tools/run_historical_qa.py '大專校院/國立臺北教育大學/臺北校區/buildings/ntue-student-center' --ref a869584a4471594662703eb3fbfd2ce671f7b948 -- blender -b --python-exit-code 1 --python continuous-column-source/verify_scene.py
python3 tools/verify_webp_publication.py --package '大專校院/國立臺北教育大學/臺北校區/buildings/ntue-student-center'
```
