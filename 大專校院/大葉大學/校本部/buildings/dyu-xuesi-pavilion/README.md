# 大葉大學學思亭｜完整方亭外觀模型

## 模型預覽

縮圖採 WebP；點圖可開啟原尺寸的無損 WebP。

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

[<img src="../../../../../docs/display/table-thumbnails/2ce03c03d0fd484acd73a946.webp" alt="實際模型預覽" width="240">](previews/front.webp)<br>實際模型預覽

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/45e8c0efabb63762723d9cd1.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d9cf6e2e99679fddf990562d.webp" alt="背面" width="240">](previews/rear.webp)<br>背面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c855c79949f29274f9f60d20.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/2f3866543be6baf71f14d6e4.webp" alt="左前側" width="240">](previews/left_oblique.webp)<br>左前側

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

[彩色可編輯 Blender](scene.blend) · [七色 3MF](model.3mf) · [無色 STL](model.stl) · [生成器](build_model.py) · [檢測與限制](QA.md)

大葉大學校本部、圖書館東側環山步道上的獨立學思亭。依校方連結的 2003–2012 年歷史照片及拍攝日期不明的官方全景製作；**不是 2026 現況測繪、不是精密比例模型或實體試印認證**。

## 保留的完整形態
四根紅色方柱、上下兩圈連續紅梁、四坡金屬屋頂向中央方帽匯聚、三側黑色水平欄杆與開放入口、低地坪、中央厚石塊與窄底座。中央方帽功能未查證，使用有背襯的不透明格紋；不是玻璃透光模擬。方帽格紋亦簡化，非精確格數。石塊用途未知，不稱桌、祭壇或紀念碑，也不添加字樣。

依正面完整照片保留兩側各三凳與前方一張獨立凳，凳下留空。後方被中央石塊遮蔽的座位細分省略，不臆造整齊後排；因此室內家具細節非完整複製。屋面接縫、欄杆支柱數、接合與比例均為可列印展示近似；屋底不杜撰隱藏工程構造。

## 尺寸與操作
整體 126 × 126 × 107 mm，含人造展示底座；記錄地坪寬108 mm、屋簷寬108 mm。沒有測量資料，不指定真實 1:N 比例。STL 不含色；3MF 展示材質不是多色擠出機配置。Blender 含同一實際網格與七材質，可修改材色及頂點；生成器提供構件參數。五張預覽均由交付網格渲染，無照片貼圖。

`python build_model.py` 生成 STL/3MF/mesh/palette；`python qa_model.py` 與 `python check_features.py` 檢查原始網格；`python rebuild.py --output ../new-clean-rebuild` 在新目錄重建場景及五張預覽；`python verify_package.py` 核對現行檔案。依 requirements.txt 安裝依賴；精確重建採 Blender 4.3.2、Pillow 13.0.0 與 libwebp 1.6.0。交換檢驗另需官方 lib3mf。

**屋簷、凳面、長橫梁及欄杆需要切片器支撐/方向規劃。薄處測試仍有失敗，詳 QA.md；沒有免支撐或成功列印保證。** 不含山坡、樹木、階梯、路燈及遠處建物。來源照片不隨包散布。

[正立面](previews/elevation.webp) · [背面](previews/rear.webp) · [俯視](previews/top.webp) · [左前側](previews/left_oblique.webp)

[現行檔案 SHA-256](SHA256SUMS) · [縮圖核對](display/preview-proof.json)。

[原始 PNG 與原發布校驗](https://github.com/hplin50643/taiwan-buildings-3d/tree/0817c1d6d6e52b8a888839bcbeeede50cc84f843/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%A4%A7%E8%91%89%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/dyu-xuesi-pavilion) · [原尺寸無損 WebP 校驗](qa/preview-webp.json)。
