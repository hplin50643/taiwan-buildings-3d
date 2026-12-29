# 國立臺北大學三峽校區｜圖書資訊大樓全組重建

這是既有 `ntpu-library-main-block-segment` 的**整體幾何替代**，不是新增一棟或增加套數。以 2014 成品照片系列及建築師公開 B1–7F 平面，重建雙高圖書館翼、兩層資訊中心、3F 低屋頂露臺、中央橋廊、2F 大道與臨湖梯端、局部 B1 下沉院。不是 2026 現況，也不是測繪或施工模型。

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

[<img src="../../../../../docs/display/table-thumbnails/95e32cb0995df6625fb4503c.webp" alt="正面斜視" width="240">](display/front-current.webp)<br>正面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/45c4879542971aca5eb06aff.webp" alt="背面斜視" width="240">](display/rear-current.webp)<br>背面斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ab6e7240c45c608b6b194e1d.webp" alt="正立面" width="240">](display/elevation-current.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8b422f24d4e048f6dd4e0f02.webp" alt="左斜視" width="240">](display/left_oblique-current.webp)<br>左斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d4f0b5bfca556d551d6f164a.webp" alt="俯視" width="240">](display/top-current.webp)<br>俯視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 檔案
- `scene.blend`：可編輯真三角網格、各面材質；沒有嵌入來源照片或外部材質圖。
- `model.3mf`：毫米單位、逐面八材質，可交換與修改；中央採光頂/橋頂用半透明顯示代理。
- `model.stl`：與 3MF 同一表面幾何；STL **不保存顏色或透明度**。
- [公開預覽](display/README.md)：五張由實際交付網格渲染的無損 WebP，縮圖可點開原尺寸。原 PNG 只在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/a2045c15d495d1610e5e8b2f81ab2b60b4e6ad3b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%A4%A7%E5%AD%B8/%E4%B8%89%E5%B3%BD%E6%A0%A1%E5%8D%80/buildings/ntpu-library-main-block-segment/previews)保留。
- `build_model.py` / `render_model.py` / `rebuild.py`：重建程式；`qa/`、`QA.md` 記錄實驗結果與限制。

## 版本與範圍
保留主要雙翼與真正中庭開放空間，中央採光頂和翼屋簷分開；各樓橋廊/斜梯採不同位置，而非層層同一模板。資訊中心只有兩個使用樓層，3F 為露臺。1F 主館與資訊中心的中央量體連續；圓井穿 2F 平台進入有限深度井腔，不全穿底座。局部下沉院不擴成整條地下中軸。保留地面門斗、兩側上 2F 梯與 S 皮側入口。

S 皮、屋簷弧度、帷幕分格、欄杆與橋身均是來源約束下的縮尺簡化；不同側皮不是直接鏡像。約 12 個井口是比例展示近似，非精確設備盤點。建築師記載 35.95 m 只作整體比例參考；沒有 RF 精尺、全套完工立面/剖面，不宣稱可反算真實尺寸。隱藏設備、室內家具、廣域湖景與鄰棟均不造。

概念圖 39–45 不作尺寸依據，尤其概念 45 的額外低樓層和預留 PV **沒有移入成品模型**。照片著作權仍屬各權利人，包內不附來源原圖。詳見 [SOURCES.md](SOURCES.md)。

## 列印限制（重要）
這是可編輯的彩色建築展示模型，**不是已驗證可直接列印的套件**。密閉玻璃橋廊內存在真實幾何空腔；SLA 可能困住樹脂，FFF 的封閉橋內支撐也未能證明可移除。未加入虛構排孔、拆件或任意封實來換取單外殼測試結果。若要實體列印，須另設計可拆/排液/支撐方案。

細欄、立梃、頂片和投影屋簷可能低於 0.8 mm 局部厚度或需支撐；全局切片的薄島警告完整保留。未實際切片器製程校準、未實印，不提供最小壁厚或結構安全保證。透明顯示也不代表可由一般列印材料直接實現。

## 重建
Python 3.12，依 `requirements.txt` 安裝依賴，Blender 4.3.2 CPU Cycles，4 threads。

```sh
python build_model.py
blender -b -t 4 --python-exit-code 1 --python render_model.py
python run_all_checks.py
python rebuild.py --output /absolute/new-empty-directory --threads 4
```

只在全新空目錄進行重建。新重建核對 4 個核心檔案的完整位元，以及 5 張暫存渲染與公開無損 WebP 的解碼 RGBA；驗證報告寫在重建輸出，原 QA 不覆寫。正常 QA 不修洞、不刪面、不重算法線、不隱藏失敗。完整歷史原件另由固定 Git commit/SHA 保留，歷史原 checksum 的既有不一致亦另披露；不以原 QA 冒充此新網格驗證。

## 校級歷史快照與既有首頁選擇

校級原批次 QA 保留初始版本紀錄，不是此全組升級版的現行幾何或驗證。現行本件請以本目錄、[來源](SOURCES.md)與[QA](QA.md)為準；活 `model-index.json` 同步新版本，套件內 `SHA256SUMS` 核對本版全檔。舊完整 42 檔（含 21 個 appearance 檔）已逐 bytes 核對固定歷史，可由[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/76586f491e45e5e72d371962efcd5ce69af13689/國立臺北大學/三峽校區/buildings/ntpu-library-main-block-segment)還原。

首頁代表仍用同一棟圖資大樓以及同一張 WebP 封面。原相容 PNG 已由同一影像取代，不代表另一套模型。
