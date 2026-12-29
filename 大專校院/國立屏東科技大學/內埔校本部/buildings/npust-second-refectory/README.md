# 國立屏東科技大學第二餐廳｜彩色完整外觀近似模型

[學校圖鑑](../../../README.md) · [內埔校本部](../../README.md) · [全部模型](../../../../../README.md)

內埔校本部；本案是第二餐廳，不是第一餐廳。範圍包含高單層主方廳、四坡紅褐屋頂、中央方形低四坡採光構件、相連東側三片低坡服務翼與中央有頂灰平面，以及削角外廊、非對稱南北外階和局部半地下外露窗帶。不是只截取屋頂，也不包含鄰棟光電板或整校。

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

[<img src="../../../../../docs/display/table-thumbnails/acd1d47ec663ea964c809de0.webp" alt="正面" width="240">](previews/front.webp?raw=true)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9438bb739b7d0d1ecb4c039b.webp" alt="背面" width="240">](previews/rear.webp?raw=true)<br>背面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d2befce96160657ae071463c.webp" alt="正立面" width="240">](previews/elevation.webp?raw=true)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/258d1ba4afdc49370dbdefec.webp" alt="左斜視" width="240">](previews/left_oblique.webp?raw=true)<br>左斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4756e5d7781d0632038f409f.webp" alt="俯視" width="240">](previews/top.webp?raw=true)<br>俯視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可開啟 1200 × 1200 的無失真 WebP。五張圖解碼後與原始 PNG 的 RGBA 像素完全相同。展示來源與雜湊見[既有縮圖證據](previews/display-webp/preview-proof.json)；其所記錄的展示頁更新前 [README](https://github.com/hplin50643/taiwan-buildings-3d/blob/1505b7c499b7af2df9eea86c556bfa2bb63cc610/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-second-refectory/README.md) 保留原樣可供比對。

[原校區校驗清冊](https://github.com/hplin50643/taiwan-buildings-3d/blob/fcb512c2d0bcde86e384e9cf899753555f62259f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/SHA256SUMS.txt) · [原學校校驗清冊](https://github.com/hplin50643/taiwan-buildings-3d/blob/fcb512c2d0bcde86e384e9cf899753555f62259f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/SHA256SUMS.txt) · [歷史逐檔版本對照](qa/historical-checksum-targets.json) 記載各列可重現的版本。原清冊不是單一提交的有效校驗，現行檔案請用本資料夾的 SHA256SUMS。

[全尺寸 WebP 與像素校驗](qa/preview-webp.json) · [原始 PNG 與歷史 QA 的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/4462bbf23342c678548c01ddf207031537105e58/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-second-refectory)。歷史 QA 記錄原始 PNG 與原發布流程；現行驗證以等像素的 WebP 為準。

## 檔案與比例
- `model.stl`：單一封閉連通外表面，無材質。
- `model.3mf`：同一三角網格，8組可編輯基礎材質。
- `scene.blend`：同網格、可編輯頂點與材質、燈光與相機；不依賴外部照片或貼圖。
- `previews/`：5 張模型實際渲染的全尺寸無失真 WebP 及瀏覽縮圖，非概念圖。
- `build_model.py`、`render_model.py`、`rebuild.py`：可重建幾何及五圖；`mesh.json`、`palette.json`保存頂點/面/配色。

展示外框約252 × 182 × 43.925 mm。圖示3970、1775、2570依建築圖常用厘米解讀為39.70m主跨等比例依據；模型3.5mm對應1m、約1:286，但並非竣工實測比例保證。外地台是有限展示支座而非地形測繪。X向東、Y向北、Z向上；西入口在−X，東翼在＋X，北階靠主廳中央、南階偏西，未作圖紙Y軸鏡射。

## 來源與版本限制
依1989年6月／1990年8月設計圖、官方1997年3月竣工記載、2012年5月遊記所刊的兩張第二餐廳外觀，以及拍攝日期未知的官方NLSC正射建立。不是2026現況或某一日四面逐窗實測；正射上NLSC2024浮水印不是拍攝日期。設計圖補服務翼和背側細部，小窗框、瓦紋、門扇與欄柵分格皆縮尺近似。採光頂依正射方形低四坡表現，不套用第一餐廳內景的16罩。

中央服務翼凹區是有頂廚房灰平面及周緣高側窗，不是挖通地的露天院。南北原服務院內細小後加物無法確證，省略，不聲稱現況全空。商店招牌、設備、內裝、地下內部與不可見屋頂空腔省略／實心化；玻璃是深色或灰綠不透明實體代理，可自行改材質，不代表真透光列印。

## 製造提醒
未實體試印，不保證免支撐或通用最小壁厚。外廊、低簷、外階下方需支撐。窗框細部約0.56mm，可能合併或消失；全局切片薄島警告與局部射線厚度詳見`QA.md`及`qa/`，不能以水密單殼代替可印保證。

## 重建與驗證
Python 需 numpy、trimesh、manifold3d、shapely、rtree；渲染使用 Blender 4.3.2 CPU，逐位元 WebP 重現使用 Pillow 13.0.0 / libwebp 1.6.0。
```sh
python verify_package.py
python rebuild.py --output /new/empty/output --blender blender --threads 4
blender -b -t 4 --python-exit-code 19 --python verify_render.py
```
`rebuild.py` 在獨立暫存中重建 4 個核心檔案和 5 張 PNG，核對原始檔案 SHA-256、RGBA 像素 SHA-256 與現行 WebP SHA-256；輸出只留下模型和全尺寸 WebP。原始渲染腳本與歷史 QA 不變，不要直接在發布資料夾執行會寫檔的舊檢查。本模型為非官方教育/視覺近似，不用於施工、結構或安全判定。
