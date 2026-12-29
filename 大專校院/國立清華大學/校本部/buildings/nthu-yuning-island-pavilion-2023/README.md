# 國立清華大學成功湖昱寧島涼亭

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

[<img src="../../../../../docs/display/table-thumbnails/7c97da03252ecd66beb08307.webp" alt="完整模型" width="240">](https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/7615944fec7d1e4a537cd9baae03081cd66fb93a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yuning-island-pavilion-2023/previews/front.png)<br>陸側入口

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/dc8f51a26e76d205b1ce66cd.webp" alt="湖側反向" width="240">](https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/7615944fec7d1e4a537cd9baae03081cd66fb93a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yuning-island-pavilion-2023/previews/rear.png)<br>湖側反向

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0d356f1789b3f88f1cd6228c.webp" alt="正立面" width="240">](https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/7615944fec7d1e4a537cd9baae03081cd66fb93a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yuning-island-pavilion-2023/previews/elevation.png)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8725b4f84a7bf2cca5f0c8db.webp" alt="俯視" width="240">](https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/7615944fec7d1e4a537cd9baae03081cd66fb93a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yuning-island-pavilion-2023/previews/top.png)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b840006655dfbb67715c7dec.webp" alt="側向" width="240">](https://raw.githubusercontent.com/hplin50643/taiwan-buildings-3d/7615944fec7d1e4a537cd9baae03081cd66fb93a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yuning-island-pavilion-2023/previews/left_oblique.png)<br>側向

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點擊縮圖可開啟同一視角的原尺寸渲染。[縮圖與原始渲染的校驗](previews/display/proof.json)。

2023 實建外觀引導的完整簡化模型；不是 2022 山牆提案、舊西瓜亭或其他清華亭。尺寸為設計 mm，非實測比例。



## 交付
- `scene.blend`：可編輯單網格與五種材質；`model.3mf`：逐三角面基礎色；`model.stl`：無色幾何。
- `build_model.py`、`render_model.py` 與驗證程式可重建；`mesh.json`、`palette.json` 保留明確幾何與配色。
- 四坡短脊、六柱兩跨、湖側三墩白平台、L 形斜背椅、對端斜紋欄，陸側入口開放。隱藏支撐與欄瓦數量簡化。
- [來源與限制](SOURCES.md)、[原始品質檢查與列印風險](QA.md)。來源照片不公開散布；未虛構銘牌文字。

## 重建
```sh
python -m pip install -r requirements.txt
python build_model.py
python qa_model.py
python check_features.py
blender -b -t 4 --python-exit-code 1 --python render_model.py
blender -b -t 4 --python-exit-code 1 --python verify_scene.py
```
`verify_exchange.py` 另需 lib3mf Python SDK，並以 `BUILD_PYTHON` 指定有 manifold3d 的解譯器。彩色材質不是印表機擠出頭對應；STL 不支援顏色。

**未實際試印，也不保證免支撐。** 屋頂下緣、懸挑平台、座椅及欄件需切片支撐與方向規劃。灰色連接底和陸側隱藏基礎是明示人工近似，不是水岸地形。

## 固定版本的 PNG 渲染校驗

從儲存庫根目錄執行。歷史 QA 在暫存副本中還原已交付的 PNG，再比對原腳本指定的位元組。
現行 WebP 另以套件發布清單核對。

```sh
python3 tools/run_historical_qa.py '大專校院/國立清華大學/校本部/buildings/nthu-yuning-island-pavilion-2023' --ref a869584a4471594662703eb3fbfd2ce671f7b948 -- blender -b -t 4 --python-exit-code 1 --python verify_render.py
python3 tools/verify_webp_publication.py --package '大專校院/國立清華大學/校本部/buildings/nthu-yuning-island-pavilion-2023'
```
