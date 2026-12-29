# 國立成功大學｜紀念校門（窮理致知牌坊）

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

[<img src="../../../../../docs/display/table-thumbnails/58c33e448eb9c310c5d06d92.webp" alt="西面斜視" width="240">](previews/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a1aaa06b2a684f7067bfd0f9.webp" alt="東面" width="240">](previews/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ad61261acb31d87602df5944.webp" alt="立面" width="240">](previews/elevation.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

西面斜視

</td>
<td width="33.33%" align="center">

東面

</td>
<td width="33.33%" align="center">

立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a967a818a1e6c5998c5e5909.webp" alt="頂面" width="240">](previews/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7fd607cf5f906de376012a6c.webp" alt="另一斜視" width="240">](previews/left_oblique.webp)

</td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

頂面

</td>
<td width="33.33%" align="center">

另一斜視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

1956 年紀念校門的**地上整體外觀近似模型**；不是測繪、修復或結構圖。官方虛擬校園將本項列在「勝利校區」，但實際位於大學路／勝利路交叉口，不是圍合校區內的一座門。

點圖可開原尺寸；[縮圖與現行模型的核對記錄](previews/render-proof.json)。五個角度的原尺寸大圖均為 1,200 × 1,200 無失真 WebP。

## 檔案與範圍

[STL](model.stl) · [可編輯 3MF](model.3mf) · [Blender](scene.blend) · [參數原始碼](build_model.py) · [來源](SOURCES.md) · [品質與限制](QA.md)

- 成品外包絡 **160 × 27 × 128 mm**。這是展示尺寸，不宣稱 1:100 或實測尺度。
- 黑色簡化須彌座、寬白柱、內退門楣、五排錯列雙層抽象如意雲紋。白色與炭黑是外觀顯示材質，不是多色列印機的擠出機配置。
- 兩面均有官方照片支援；頂端看不到的表面採平整封口，不代表真實歷史構造。厚度依斜照估計。
- 中文碑文及題款**全部留白**，沒有以不相符的字體或杜撰筆畫冒充原書法。西側實物為校名、東側為「窮理致知」。
- 原創雲紋保留圓肩、中央瓣與階層浮雕，不是圓點矩陣。此版前後各 97、端面各 8，共 210 朵；總數呼應官方記載，但**位置、輪廓與各面分配是近似重排，並非逐朵測量復刻**。
- 整體高寬比採 1:1.25；須彌座上方門洞以寬 106 mm、高 106/1.61 mm 作近似設計依據；比例文字未定義精確量測端點，不能當作原物各端點已精確驗證。參考照片有透視及拼接差異，比例數字不是實測尺寸。
- 道路、行道樹、鄰房、燈具、反光片、管線、地下基礎與內部砌體均未重建。沒有新增連接兩座基腳的假道路底板。

## 製造提醒

這是**需支撐評估的數位近似模型，未實體試印**。直立輸出時門楣形成約 106 mm 大跨距，不能當作無支撐可列印；可在切片器另行評估改向、支撐或拆件。雲紋根部已融合本體，沒有浮空獨立小殼，但 0.27 mm 階肩與雲尖可能不完整保留。全域截面通過不代表所有細節通過：局部雲尖有 19 個取樣高度未通過嚴格 0.8 mm 存活篩查，完整報告保留。

## 重建

安裝 `requirements.txt` 所列 Python 套件後執行 `python build_model.py`、`python qa_model.py`、`python check_features.py`；用 Blender 背景模式執行 `render_model.py`。交換格式與場景核對腳本另見 `verify_exchange.py`、`verify_scene.py`、`verify_render.py`。原始照片未附於公開包。

請在暫存副本重繪，不將產生的 PNG 放回主分支。另裝 Pillow 後，`python verify_package.py` 核對交付圖與歷史紀錄；Blender 場景的獨立重繪由 verify_render.py 對照原 PNG 校驗碼。另用 `python previews/verify-rendered.py REPLAY_DIR` 比對重繪像素。[頂面原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/b285110f112958c3af4c2c4cec065108514c7564/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8B%9D%E5%88%A9%E6%A0%A1%E5%8D%80/buildings/ncku-commemorative-gate-1956/previews/top.png)仍可追溯。

本次轉換的歷史原圖：[立面原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/8b50d027760f7759ec26c9a8e7cf391298db314e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8B%9D%E5%88%A9%E6%A0%A1%E5%8D%80/buildings/ncku-commemorative-gate-1956/previews/elevation.png)。

本次轉換的歷史原圖：[東面原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/b31873b9a6da492a83dfcb04848b45871211c77c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8B%9D%E5%88%A9%E6%A0%A1%E5%8D%80/buildings/ncku-commemorative-gate-1956/previews/rear.png) · [另一斜視原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/b31873b9a6da492a83dfcb04848b45871211c77c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8B%9D%E5%88%A9%E6%A0%A1%E5%8D%80/buildings/ncku-commemorative-gate-1956/previews/left_oblique.png)。

本次轉換的歷史原圖：[西面斜視原 PNG](https://github.com/hplin50643/taiwan-buildings-3d/blob/4ccc512070432dbe631bcef3de3acd83e06facc3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8B%9D%E5%88%A9%E6%A0%A1%E5%8D%80/buildings/ncku-commemorative-gate-1956/previews/front.png)。
