# 國立臺灣大學｜傅園斯年堂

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

[<img src="../../../../../docs/display/table-thumbnails/2fe58d7413761b50fc886925.webp" alt="模型前斜視圖" width="240">](display/full/front.webp)<br>模型前斜視圖

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/212d99545d506b7763596730.webp" alt="正面" width="240">](display/full/elevation.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d743101cbe0917c1f0b51d0f.webp" alt="背斜" width="240">](display/full/rear.webp)<br>背斜

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/2e4ae58e972e3625e9bba5cd.webp" alt="頂面" width="240">](display/full/top.webp)<br>頂面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7b18f2e7c94c87e852b8524f.webp" alt="左前斜" width="240">](display/full/left_oblique.webp)<br>左前斜

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點選縮圖可開啟原尺寸無損 WebP。[原始 PNG 歷史存檔](https://github.com/hplin50643/taiwan-buildings-3d/tree/248d0f26bf5866b9cc7b4c89af0c8a5be026cbbb/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-si-nian-memorial-hall/previews)保留原始位元組校驗；既有縮圖與來源紀錄不變。

**2009–2011 公開照片歷史完整外觀近似**，非2026現況測繪。短4長6、角柱共用共16柱的矩形柱廊；雙坡綠屋頂、前後三角山牆、三階平台與中央矩形紀念墓座。


| 檔案 | 用途 |
|---|---|
| [model.stl](model.stl) | 單體幾何，無色彩 |
| [model.3mf](model.3mf) | 5材質逐面色彩，可編輯；非多色列印機映射 |
| [scene.blend](scene.blend) | 相同三角網格、材質、相機燈光，可直接編輯 |
| [build_model.py](build_model.py) | 可重建幾何與3MF |
| [SOURCES.md](SOURCES.md) | 來源、年代、觀察與省略 |
| [QA.md](QA.md) | 原始拓樸、截面、薄特徵及支撐限制 |

## 比例與限制
模型約96×144×106.8mm，未取得實測尺寸，沒有保證比例尺。後立面局部遮擋；精細盾紋雕花、文字、瓦片數與園區方尖碑／水池皆省略。不是傅鐘模型，也不是整座傅園。

**未實體試印，不是免支撐模型。** 雖然原始網格拓樸通過，屋簷橫切仍有薄片警告，白天花與楣梁存在大跨度懸空；須在切片器評估方向、支撐、縮放或分件，不保證FFF可印或強度。

## 重建與核對
以 [requirements-rebuild.txt](requirements-rebuild.txt) 與 Blender 4.3.2 於新目錄重建，校驗原始 PNG 的 SHA-256 與公開 WebP 像素。不覆寫交付模型、原始校驗紀錄或來源資料。拓樸、建築截面及局部特徵分別見 [qa_model.py](qa_model.py)、[check_architecture.py](check_architecture.py) 和 [check_features.py](check_features.py)；交換驗證需 lib3mf SDK。
```sh
python verify_package.py
python verify_full_webp.py --strict-retired
python rebuild.py --output ../independent-rebuild-new --blender blender --threads 2
blender -b -t 2 --python-exit-code 19 -P verify_render.py
```
歷史建模原始依賴記於 requirements.txt。5張1200px圖片由實際交付3MF三角面、CPU Cycles固定種子渲染，不使用參考照片貼圖或AI外觀替代。

授權見[LICENSE](LICENSE)，不涵蓋外部來源照片。

[現行檔案 SHA-256](SHA256SUMS) · [縮圖來源與校驗](display/preview-proof.json) · [無損 WebP 校驗程式](verify_full_webp.py)。
