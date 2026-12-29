# 國立政治大學樂活小舖

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/08e1b8ee36b9d8c0e245c251.webp" alt="正面" width="240">](<previews/front.webp>)

</th>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c50aa7d5217385c466135e4b.webp" alt="背面" width="240">](<previews/rear.webp>)

</th>
<th width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4a98ffab044bd2c44762a554.webp" alt="頂視" width="240">](<previews/top.webp>)

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

正面

</td>
<td width="33.33%" align="center">

背面

</td>
<td width="33.33%" align="center">

頂視

</td>
</tr>
</tbody>
</table>

[山下校區圖鑑](../../README.md) · [政大圖鑑](../../../README.md) · [全部模型](../../../../../README.md)

官方PDF記錄外觀／簡易平面參考版，資產編號 **60-13**。兩層L形主樓、右側兩bay局部B1與同高梯間，保留左端寬階、長面長廊／坡道、右外階、B1內梯及內凹小階。鄰棟樂活館（60-12，校圖A12）、獨立棚架及整片道路／景觀不納入。

## 檔案

- `scene.blend`：可編輯頂點與8種材質的Blender場景。
- `model.3mf`：逐三角形材質索引的毫米制彩色模型。
- `model.stl`：同一表面的單色列印交換格式；STL本身不含顏色。
- `previews/`：同一網格的五張實際渲染。
- `build_model.py`、`render_model.py`、`rebuild.py`：幾何、渲染及獨立目錄重建。

## 範圍與限制

依五張官方外觀照／簡圖共同柱梯框架建構。兩翼皆兩層；左翼在平面較深，不當成更高塔樓。上層鏤空磚以不透明背板與粗略淺浮雕近似，下層是實際店舖牆面／門窗代理與開放雨棚下長廊，非整層透空。B1僅右兩bay，保留與梯間相通的負空間，不填成滿底地下室。屋頂在可見女兒牆高度作有界平頂近似，不增未知塔體、設備。

來源為消防簡圖而非完整竣工立剖面；高度、細窗、階坡坡度、材質色與未見立面細節為近似，室內隔間未重建。非B1區僅有限貼樓周界地腳與階坡接地代理，底下中間保持開放；共同模型datum不是測量地形。局部外階地坪設定z2、B1模型截底z0；左寬階、右短階及內凹小階腳各有可見有限低平台與有界斜面，長坡低端接連續右側地坪。斜面僅表達局部接地與模型切界，不是現場坡度／高程重建。右梯保兩層真側門／有限接收凹腔；上梯是有限厚階板，保下方B1階路頭空，並以原well內西側窄走道與南腳landing有限接續。不宣稱完整室內交通或現場法規淨高。攝影日期未知，不代表已核實2026現況。山下校區是官方校圖與相鄰樂活館照片的綜合定位，A12不是本舖自身標號。

未經實際列印或切片路徑認證。細磚、雨棚柱、欄杆與框線有小於0.8毫米特徵；懸挑及地下層周邊可能需支撐。保留的地下負空間仍需依製程確認支撐、排液／通氣及材料殘留；不保證免支撐或直接可印。水密／自交檢查與薄件警告見`QA.md`。

## 模型預覽與下載


[可編輯 Blend](scene.blend) · [彩色 3MF](model.3mf) · [單色 STL](model.stl) · [原 QA 重建來源 ZIP（封存）](rebuild-source.zip) · [來源](SOURCES.md) · [數值檢驗及製造限制](QA.md)

模型約 158.40 × 75.60 × 40.80 mm；尺寸、細窗及高程為比例近似。

### 展示與原始 QA

現行展示共五張無損 WebP：[正面](previews/front.webp)、[背面](previews/rear.webp)、[頂視](previews/top.webp)、[正立面](previews/elevation.webp)、[左斜視](previews/left_oblique.webp)。使用 Blender 4.3.2、Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py` 只更新展示圖；`python rebuild.py --output /新的獨立目錄` 在外部重建模型與展示圖。歷史原始 PNG 僅於隔離暫存重渲染供 QA 對照。原 PNG 與 SHA-256 保存在固定版本：[最初 QA 渲染清冊](https://github.com/hplin50643/taiwan-buildings-3d/blob/3e362d0479c265ee35cdccca0de393660c705d92/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E5%B1%B1%E4%B8%8B%E6%A0%A1%E5%8D%80/buildings/nccu-lohas-shop/qa/render-manifest.json)及[原始預覽目錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/3e362d0479c265ee35cdccca0de393660c705d92/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E5%B1%B1%E4%B8%8B%E6%A0%A1%E5%8D%80/buildings/nccu-lohas-shop/previews)。原 `rebuild-source.zip` 仍按原樣保留供歷史 QA 查證，現行重建以目錄中腳本為準。
