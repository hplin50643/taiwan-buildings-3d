# 日月潭向山行政暨遊客中心｜完整雙翼建築

## 模型預覽

以下九張均由本包實際模型渲染；表格以 WebP 縮圖載入，點選可看原尺寸無損 WebP。 [檔案校驗碼](SHA256SUMS)。

以下九張皆來自本包的實際模型幾何與材質，**不是建築原照**。四張單翼立面暫時隱藏另一翼與地面，以實際合併網格的三角面檢視；地面關係圖是模型高度 2.5 mm 的水平剖切，不是室內平面設計。

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

湖側完整北立面

</th>
<th width="33.33%" align="center">

雙翼斜視

</th>
<th width="33.33%" align="center">

完整屋頂俯視

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/53b4c0f766b38c91b2629943.webp" alt="湖側完整模型" width="240">](display/full/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/a8da23897b770c4c5ebde2d7.webp" alt="雙翼斜視模型" width="240">](display/full/oblique.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/bac4424cceced4986654d530.webp" alt="屋頂俯視模型" width="240">](display/full/top.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

行政翼西立面對照

</td>
<td width="33.33%" align="center">

行政翼東立面對照

</td>
<td width="33.33%" align="center">

遊客翼東立面對照

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/f8e67a91c7e1bbd97343aa0c.webp" alt="行政翼西側模型" width="240">](display/full/admin-west.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/d3d154f124571ffb801c6cc7.webp" alt="行政翼東側模型" width="240">](display/full/admin-east.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/8c65907b03a45a07ab69ee2b.webp" alt="遊客翼東側模型" width="240">](display/full/visitor-east.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

遊客翼西立面對照

</td>
<td width="33.33%" align="center">

雙層次開放雨棚

</td>
<td width="33.33%" align="center">

地面與開口關係剖切

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/572f5d07dcec6a71e39f43c8.webp" alt="遊客翼西側模型" width="240">](display/full/visitor-west.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/333909bdb78743497f8aebe0.webp" alt="兩道開放雨棚模型" width="240">](display/full/canopy-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../docs/display/table-thumbnails/a5526992abaa389f7d7553b5.webp" alt="模型水平剖切" width="240">](display/full/ground-plan.webp)

</td>
</tr>
</tbody>
</table>

**2010 完成設計的微縮外觀詮釋，不是現況測繪。** 以建築師完整 1F／2F／RF 圖、五個立面及完成建築照片交叉核對；個別照片拍攝日期未確認，不能稱為已測量的 2026 現況。設計：**Norihiko Dan and Associates**；專案頁攝影署名：**Anew Chen**（頁面層級）。

## 下載與編輯

- [`xiangshan-whole-2010.stl`](xiangshan-whole-2010.stl)：單一封閉外觀網格，不含色彩。
- [`xiangshan-whole-2010.3mf`](xiangshan-whole-2010.3mf)：同一網格的逐三角面基礎色材質，不是列印機／擠出機設定檔。
- [`xiangshan-whole-2010.blend`](xiangshan-whole-2010.blend)：Blender 原生檔；顯示合併列印網格，另附預設隱藏的 `EDITABLE authored components (hidden; overlaps pre-union)` 集合。元件可獨立移動與改色；它們仍有布林合併前的重疊，**不能直接當成完成列印檔**。
- [`parameters.json`](parameters.json) 與 [`build_model.py`](build_model.py)：可重建的屋頂高度、坡度、厚度及原創幾何程式。`construction-parts.json` 保存元件；`mesh-data.npz` 保存合併網格、材質及診斷分組。

## 保留的整體形貌

這是**同一處地標的完整兩翼**，不分開計數。行政翼較長、內陸端尖收；遊客翼較寬、外肘與內陸端圓轉。兩翼分別保留綠屋頂、鋪面帶、長形凹入屋頂路徑與回折；屋頂連續下降接近內陸地面，不是平頂帽蓋或鏡像迴力鏢。

兩道湖向雨棚真的透空，支撐端形狀不同；行政翼具有兩層玻璃帶，遊客翼以較低單層立面為主，**未把 2F 圖上的屋頂幾何當成完整第二層使用空間**。同時納入水池、低矮擋邊、中央植栽庭院、穿越水面的步道及內陸接地段。

模型約 **281 × 218 × 17.8 mm**。這是桌面展示的歸一化尺寸，**不是實測比例尺**；圖上的 1:1500 未被當成公尺校正。底層僅約 1.1 mm 的模型封底，不是建築的大型高台、地下室或完整基地地形。

混凝土、藍灰玻璃、植栽、鋪面與池水以照片可辨的材質家族設定；**沒有校色或真實 RGB／RAL 測量，沒有原照貼圖，也沒有把陰影或夜間燈色烘焙成外牆顏色**。

## 來源、限制與權利

- [Norihiko Dan and Associates 專案頁](https://www.dan-n.co.jp/%E6%97%A5%E6%9C%88%E6%BD%AD%E9%A2%A8%E6%99%AF%E7%AE%A1%E7%90%86%E5%87%A6)：完成建築照片、完整平面及五個立面；© Norihiko Dan and Associates。攝影署名 Anew Chen 為頁面層級，不另猜測各張攝影者。
- [`sources.json`](sources.json) 保存來源網址與署名；[`evidence-map.json`](evidence-map.json) 列明各部位的證據與簡化。
- 沒有公開原圖、圖說、HTML、裁切、描圖向量、照片背景或照片材質。來源沒有已確認的開放授權；可瀏覽與署名不等於授權。詳見 [`RIGHTS-AND-RESPONSIBILITY.md`](RIGHTS-AND-RESPONSIBILITY.md)。

屋頂與曲面底部的精確曲率、牆厚、局部階差、扶手、排水、門五金、玻璃分格與鋪面分縫均有簡化；小型混凝土裂縫、未定位的狹縫或照片近景細節不任意補造。室內、個別商店、招牌、車輛、人物、遠山、停車場與其他設施不在範圍。沒有施工剖面或測繪資料，因此不提供工程、結構、無障礙或安全合規保證。

## 重建

需 Python 3.12、[`requirements-model.txt`](requirements-model.txt) 內套件，另裝 Blender 4.3.2。`lib3mf` 可置於同一環境，或由 `--export-python` 指定另一個環境。

```bash
python reproduce.py --out rebuilt --blender blender --export-python python
python verify_reproducibility.py --out . --blender blender --export-python python
```

只讀本包程式與數值，不需要網路、來源照片、圖說、外部材質或 Blender 外掛。固定種子與 CPU 執行緒可在已驗證環境重現九張 PNG；不同 Blender／Cycles 或硬體版本不保證逐位元相同。

原尺寸 WebP 的 [像素及檔案校驗紀錄](display/lossless-proof.json) 保存來源與新檔各自的 SHA-256；[原 PNG 固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/1c6c13e10ba5b9f4ebd59943ed4851e4be1205b3/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/xiangshan-whole-2010/previews)及[原驗證程式](https://github.com/hplin50643/taiwan-buildings-3d/blob/1c6c13e10ba5b9f4ebd59943ed4851e4be1205b3/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/xiangshan-whole-2010/verify_reproducibility.py)可追溯。原生場景的 PNG 攝影輸出路徑不變，只在重建暫存目錄產生 PNG。要核對現行交付，也可執行 [完整驗證程式](verify_xiangshan_full.py)，它會在暫存目錄重新渲染九個角度，並重開原生場景核對。

## 驗證與列印注意

`qa/` 保存重載 STL 的邊／頂點拓樸、完整三角面交叉檢查與負例、3MF 嚴格讀回、水平截面、十二條開放／阻擋射線、兩翼接地高度趨勢與端點實體接觸、屋頂回折凹深與填平負例、原生檔編輯並重開、PNG 中繼資料及原生檔固定字元緩衝清查。另從公開輸入乾淨重建，核對幾何與九張 PNG 的位元組和實際像素。

**這不是實體列印或切片器認證。** 長跨雨棚與行政翼外側的薄片通道需要支撐／橋接評估，不能為省支撐而填實透空空間。細框、鋪面線與矮牆可能小於特定噴嘴可辨尺寸；縮小會更脆弱。請自行核對平台、比例、材料、支撐與機台能力；3MF 色彩不代表已配置多料列印。
