# 弘光 G 圖資群｜25 條窗格直肋左右側返同材質延續

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%">

前斜視

</th>
<th width="33.33%">

後斜視

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/3f1d5e09eb55d893f8ab0afd-640.webp" alt="前斜視" width="240">](preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="後斜視" width="240">](rear.webp)

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](front.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](back.webp)

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](west.webp)

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](east.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂視" width="240">](top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="前低館窗格" width="240">](entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="25條直肋前緣與側返（含推論）" width="240">](facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="中性屋皮後高棟" width="240">](roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

十張皆為同一現行補色模型的 WebP 縮圖；點圖可查看同一視角的原尺寸 WebP。[縮圖來源與校驗](display/preview-proof.json) · [現行檔案校驗](CONTINUOUS-FINS-SHA256SUMS)。

## 本次弘光 G 圖資群窗格直肋側返補色

僅替前低圖書館 25 條原窗格直肋的左右側返延用既有淺白槽 0，共 50 個完整原矩形／200 原三角。原 50 個白色前緣全部保留；新白 250／未知中性 2,242 面。中性槽 1 原名明列 UNVERIFIED，不把一般混凝土已色域當作未上色。原 2,492 三角、頂點、面序、STL bytes 與色盤 bytes 全不變，不切面、不補窗格或細節；前低館與後資訊高棟仍同一原模型群，不拆棟計數。

25 條中心 x=−38、−34…58 mm，每側面 x=中心±0.575、y=−25.1…−20.1、z=41…48 mm。逐一檢查全部三頂點有限邊界、外向法線、四角與原邊界分段；每完整矩形 4 原三角，面積 5×7=35 mm²，總 1,750 mm² 精確吻合。每域均為全部共面連通分量，前邊完整鄰接一個原白面，全部 608 共面域維持單材。x=−42 的第 26 條被原左量體吞掉，不補造不存在的面。

親看官方 lib.png，前窗格白色直肋與可見淺白側返能與反光玻璃區分；整個原 5 mm 深側返仍為同一構件材料延續推論，遮蔽區不冒稱獨立照片確證。原粗化直肋數量、斷面與進深不因此獲得測繪認證。照片拍攝日未知，2025/04 上傳路徑不是攝影日期，不宣稱 2026 現況或精確色票。本輪不新增 Commons 來源，不使用照片貼圖。

直肋背面、頂底、玻璃背板、橫框、圖書館字牆、粉色長簷與暗底、低層石牆、入口、階梯、左塊體、後高棟、右塔及基座全部不新增色。原配色仍局部未完成，非施工圖／實測模型；未實際列印或多料切片。原照只在私人研究，不入公開包。

舊 QA、來源、原建模／補色入口及舊校驗表保留原 bytes。新版驗證在 `qa-continuous-walls/`，校驗為 `CONTINUOUS-FINS-SHA256SUMS`。root scene 與十視角 PNG 更新為本輪配色；舊文件的 50 白面及「只前面」限制屬歷史範圍。新版 3MF 完整保留原 float 座標；lib3mf strict 讀入精確對回 STL，臨時材質編輯重存差另記，不作交付幾何。

`rebuild-continuous-fins.zip` 含固定 SHA 的原公開 baseline NPZ、STL、域報告與新腳本，不含照片。新版入口 `python build_continuous_fins.py`、`python verify_continuous_exchange.py`；Blender 原圖位元組核對見下方的歷史 QA。原 `colorize_model.py`／`export_appearance.py` 是歷史入口，不用於新版；原製造限制全部保留。

以固定版本的原始 PNG 做重渲染位元組核對。安裝套件後，從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/弘光科技大學/校本部/buildings/hku-g-library-information" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 \
  -- sh -ec '
    blender -b --python-exit-code 1 --python render_continuous_fins.py
    blender -b --python-exit-code 1 --python verify_continuous_scene.py
'
```

現行預覽依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)校驗。

場景僅同步更新 source_mesh_sha256 以對應本次含材質指派的 color-mesh.npz，並更新 scope，明示 25 條直肋左右側返同淺白推論；玻璃背板、橫框、粉色長簷與後高棟未改，攝影日期未知。原簡化幾何、未知建築後側維持中性，以及非現況、未實際列印的限制仍保留；非遮蔽面獨立照片證實；其餘原屬性、全部材質定義與幾何不變。兩槽 palette.json 原 bytes 完全保留，既有槽名稱只描述原前緣觀察，不表示側返也有逐面直接證據。

本頁為現行說明。舊版原文、原圖和校驗碼只供歷史查考，請見[原版公開套件](https://github.com/hplin50643/taiwan-buildings-3d/tree/3a0e6c0f6de079d98f0db3c22d8e47437e3ba765/%E5%BC%98%E5%85%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hku-g-library-information)；舊的配色範圍不代表目前模型。

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%BC%98%E5%85%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hku-g-library-information/README.md)。
