# 國立政治大學 大仁樓

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d8e96c093069d6c3b672579b.webp" alt="長窗面" width="240">](<previews/front.webp>)

</th>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/eb57dc11458ed93c0795af46.webp" alt="未見側近似" width="240">](<previews/rear.webp>)

</th>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9b74962d0532c404db6e3bec.webp" alt="頂視" width="240">](<previews/top.webp>)

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

長窗面

</td>
<td width="33.33%" align="center">

未見側近似

</td>
<td width="33.33%" align="center">

頂視

</td>
</tr>
</tbody>
</table>

[山下校區圖鑑](../../README.md) · [政大圖鑑](../../../README.md) · [全部模型](../../../../../README.md)

彩色四層主體幾何研究模型；官方建物編號60-20、校圖A25（20），山下校區。依官方外觀照片及消防平面簡圖建立長形主體、中央回折樓梯、長廊、左側細分房間、二樓中央入口與有界外階／坡道；不包含完整校園地景。

- `scene.blend`：可編輯網格、六種材質與相機。
- `model.3mf`：毫米單位、逐三角面材質；可修改頂點與材質。
- `model.stl`：單色幾何交換格式，不保存顏色。
- `previews/`：同一網格的五個視角。
- Python生成、檢查及重建程式：見 `requirements.txt`、`QA.md`。

## 範圍與限制

平面採共用60×9正規化座標、每單位2.5毫米；不是實測公尺或測繪比例。四層、無地下室；內梯為有限厚度階板及轉折平台，非填實樓層。入口配對為二樓候選；兩照片作同一廊側的不同視角候選，不據此聲稱背面全見。

屋頂為低平近似封閉；未增加塔樓。未見背側窗、窗格、室內隔間、階梯級數與高度、坡道坡度、材料色彩均簡化，不能作建築、結構或無障礙施工依據。來源攝影年份未知，不能視為2026年現況驗證。

尚未實體試印。薄窗片、框、扶手、有限階板及封閉室內上方可能需要放大、支撐、調整方向與材料，並檢查封腔、支撐與殘料移除；不保證免支撐、最小壁厚或直接可印。

來源與權利見 `SOURCES.md`；不含原始照片、圖紙、PDF、標誌或第三方貼圖。

## 模型預覽與下載


[可編輯 Blend](scene.blend) · [彩色 3MF](model.3mf) · [單色 STL](model.stl) · [原 QA 重建來源 ZIP（封存）](rebuild-source.zip) · [來源](SOURCES.md) · [數值檢驗及製造限制](QA.md)

模型約151.00 × 43.75 × 34.92 mm，非建築實測尺寸。175切層中53層薄警保留；另有768個獨立法線樣本，其中422個低於0.8 mm、最小約0.17324 mm。這與512個builder樣本（258個低於0.8 mm）分開，兩者都不是全域最小壁厚認證。54內階、18外階、轉折與坡道有限走帶共6870個獨立路徑點及80首擊測試；下平台最靠牆15個頭空點碰既有柱，另核有限連通走帶y−5.7..−4.8，不表示全平台無障礙或法規認證。薄階板、窗框、百葉及多層空腔需支撐／困料評估；未實體試印。

### 展示與原始 QA

現行展示共五張無損 WebP：[正面](previews/front.webp)、[背面](previews/rear.webp)、[頂視](previews/top.webp)、[正立面](previews/elevation.webp)、[左斜視](previews/left_oblique.webp)。使用 Blender 4.3.2、Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py` 只更新展示圖；`python rebuild.py --output /新的獨立目錄` 在外部重建模型與展示圖。歷史原始 PNG 僅於隔離暫存重渲染供 QA 對照。原 PNG 與 SHA-256 保存在固定版本：[最初 QA 渲染清冊](https://github.com/hplin50643/taiwan-buildings-3d/blob/427fbb734dd4f91ac3a852d6cae5c5b3f919f934/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E5%B1%B1%E4%B8%8B%E6%A0%A1%E5%8D%80/buildings/nccu-daren-hall/qa/render-manifest.json)及[原始預覽目錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/427fbb734dd4f91ac3a852d6cae5c5b3f919f934/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E5%B1%B1%E4%B8%8B%E6%A0%A1%E5%8D%80/buildings/nccu-daren-hall/previews)。原 `rebuild-source.zip` 仍按原樣保留供歷史 QA 查證，現行重建以目錄中腳本為準。
