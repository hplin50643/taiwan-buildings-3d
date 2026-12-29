# 國立高雄大學污水及中水處理場主建物：歷史照片外觀近似

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

實際模型

</th>
<th width="33.33%" align="center">

實際模型

</th>
<th width="33.33%" align="center">

實際模型

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/catalog/91ef9ea1d76d29a6fde71732-640.webp" alt="主視角" width="240">](previews/front.webp?raw=true)<br>主視角

</td>
<td width="33.33%" align="center">

[<img src="previews/readme-front_elevation-640.webp" alt="主入口立面" width="240">](previews/front_elevation.webp?raw=true)<br>主入口立面

</td>
<td width="33.33%" align="center">

[<img src="previews/readme-inferred_rear-640.webp" alt="推定另一短端局部" width="240">](previews/inferred_rear.webp?raw=true)<br>推定另一短端局部

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="previews/readme-neutral_long_side-640.webp" alt="遮蔽長側中性處理" width="240">](previews/neutral_long_side.webp?raw=true)<br>遮蔽長側中性處理

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bc3ffdcc60f21e0208a43f01.webp" alt="頂視圖" width="240">](previews/top.webp?raw=true)<br>頂視圖

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0e27dbf5e45c0511edeac950.webp" alt="方罩細節" width="240">](previews/roof_detail.webp?raw=true)<br>方罩細節

</td>
</tr>
</tbody>
</table>

其中 4 張改用最長邊 640 像素的 WebP 縮圖。點圖可開啟對應的原尺寸檔；無損 WebP 保留原 PNG 的完整 RGBA 像素。[替換前的預覽目錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/2eea19f8bec17c09e5e8536375716b59ee54bcec/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-sewage-main/previews)可供核對原檔。

此模型只呈現官方歷史照片中的地上主建物，不是整座污水／中水處理場、現況測繪、精確全棟復原或運作設備模型。沒有地下池槽、前方花台／水池、管路、植栽及室內機電。未攝清楚的長側採中性封閉，不能把空白牆當成已確認的實景。

## 已完成範圍
- STL、七色基礎材質 3MF、可編輯 Blender 場景與重建 Python、六張實際模型渲染。
- 主入口中央凹入門洞、門上三個獨立上窗、兩側高窗網格。右側 4欄×3列有照片支持；左側局部受植栽遮蔽，採同寬可見格線支持的近似節奏，不宣稱逐格全部證實。
- 屋頂單列六個方罩由遠景照片可辨；間距、截面和葉片數簡化。方罩內部為實心背板，不是功能性通風設備，沒有把屋頂設備內部當作已知。
- 第四張照片透視支持推定另一短端的一部分，僅做已見寬窗 4×3 與窄窗 2×3；其絕對平面掛位仍是示意。畫面裁切外及植栽遮蔽區不補造窗列。

## 尺度、年代及列印限制
- 設計參考主體 16 × 32 × 6.2 m、方罩頂約 8.55 m，皆為照片比例估計而非實測尺寸；主體正面寬／高約 2.58。沒有由未確認的總樓地板面積反推尺寸。
- 每估計公尺縮為 5 mm，含展示底座約 94 × 174 × 45.25 mm；底座非實際場區地形。
- 官方舊頁未提供照片拍攝日期。公開航照用來檢視校址環境，不足以唯一對應歷史方罩建物的屋頂；沒有把後來太陽能板和歷史照片拼接宣稱同一時點現況。
- 未實體試印或切片測試；浮雕窗框／百葉、頂部細框為顯示用途簡化。幾何封閉與連通並不保證任意印表機、比例、材料的列印成功，也不是最小壁厚認證。
- 3MF 為 core 基礎材質，已用 XML 和數值比對，未宣稱通過 lib3mf 全規格驗證。部分切片器需要自行指定線材顏色。
- BLEND 中隱藏部件是可編輯的原始重疊建構件，不是已切分的獨立列印件；預設可見物件為與 STL/3MF 相同的布林合併網格。

屋頂方罩細節與頂視兩張展示圖改用 1200 × 900 無損 WebP，與原 PNG 的 RGBA 像素逐一相同。主視角、主入口立面、推定另一短端局部與遮蔽長側、模型、場景和既有 QA 不變。用 Blender 4.3.2 與 Pillow 13.0.0（libwebp 1.6.0）執行 `python export_display_webp.py` 可重新輸出這兩張 WebP，不覆寫交付場景或其他視角；工具會先核對渲染像素的 SHA-256。需要原始 PNG 位元時，請下載固定版本的 [原方罩細節 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/8afffd0831646b57b330bc2527abe5b5905e64ee/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-sewage-main/previews/roof_detail.png) · [原頂視 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/8afffd0831646b57b330bc2527abe5b5905e64ee/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-sewage-main/previews/top.png)。Blender 重渲染的時間與路徑欄位可能不同。

[原發布逐檔清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/8afffd0831646b57b330bc2527abe5b5905e64ee/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-sewage-main/manifest.json)保留於原提交；本目錄的校驗表與清單對應目前展示檔。

## 檔案與預覽
[STL](model.stl) · [七色 3MF](model.3mf) · [Blender](scene.blend) · [來源](SOURCES.md) · [QA](QA.json)


重建：使用 numpy、trimesh、manifold3d 執行 build_model.py；Blender 4.3 執行 render_model.py。幾何格式核驗使用 validate_model.py；以 Blender 重開 scene.blend 後執行 verify_scene.py。輸出模型使用 mm。
