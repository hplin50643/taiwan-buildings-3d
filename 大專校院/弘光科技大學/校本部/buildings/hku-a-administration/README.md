# 弘光 A 行政／舊教學群｜左屋緣端面同材質延續

## 模型預覽

表內為現行六面補色模型，縮圖使用 WebP；點圖可查看原尺寸 WebP。

<table width="100%">
<thead>
<tr>
<th width="33.33%">

總覽

</th>
<th width="33.33%">

背側

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/9a0fb93efbd2bf8c49f0f5e7-640.webp" alt="總覽" width="240">](preview.webp)<br>總覽

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="背側" width="240">](rear.webp)<br>背側

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](front.webp)<br>正面

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](back.webp)<br>背面

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](west.webp)<br>西側

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](east.webp)<br>東側

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂面" width="240">](top.webp)<br>頂面

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="左屋cap（含左端推論）" width="240">](entry-detail.webp)<br>左屋cap（含左端推論）

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="中央近似群" width="240">](facade-detail.webp)<br>中央近似群

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="屋緣" width="240">](roof-detail.webp)<br>屋緣

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

## 本次弘光 A 左翼屋緣端面補色

僅將既有左屋 cap 的最左側端面 2 個原三角 [1094,1095] 延用原暖白色槽 0；原 4 個白面全保留，其他 1,208 面不變。新版 6 白／1,204 未驗證中性。中性槽 1 明確為 UNVERIFIED，並非把具名混凝土視作未上色。原 607 點、1,210 三角、面序、STL 與色盤 bytes 全保留，不切面、不改幾何；A 行政／舊 A 教學群為同一原項目，不增加棟數。

唯一新增域 x=−70、y=−13.5…29.5、z=48.2…50.2 mm，外法向 −X。全部原頂點在有限邊界內，兩原三角完整覆蓋四角矩形，解析面積 43×2=86 mm²，與三角解析面積相同。域等於完整共面連通分量，2 mm 前邊完整鄰接原白面，324 個共面域全維持單材，不以中心點截取或補新碎面。

本輪親看校方行政單位頁原照，SHA 符合原登記。照片中央拱窗、紅肩、左長翼及 A 教學大樓導覽牌辨識同群；左長翼最上窄屋緣及受樹遮的端角呈白色族。模型側端完整 43 mm 進深沒有在照片中全見，這一段明確採同一屋 cap 的同構件色族延續推論，並非全側面獨立實照確證。原粗化實心 cap、厚度、進深與未建細接縫不因補色獲得實測認證。2021/01 是圖片上傳路徑，不是拍攝日；不宣稱 2026 現況、精確 HEX 或校準材質。

屋 cap 頂面不推為立面同色；底面照片可見暗槽／陰影，故不塗白。後緣 y=29.5、右端 x=4 未與原白前緣直接相鄰，也不連鎖擴色。紅肩、金徽、混色教室牆、玻璃、窗洞、中央群、右低翼、未知背面、台階基座全不變。仍是局部補色未完成，非施工圖、非測繪模型，未實印或驗證多料切片。STL 本身無色。

來源原照只私人研究，不入公開包、不作貼圖，不推定再散布或商用許可。舊 QA、來源、原建模及舊補色程式、舊校驗表保持原 bytes；「4 白面／只正面」為前版資料，已連結至下方固定版本。新版 QA 在 `qa-continuous-walls/`，新版校驗表 `CONTINUOUS-CAPEND-SHA256SUMS`；root scene 與十視角 PNG 更新。

新版入口 `python build_continuous_capend.py`、`python verify_continuous_exchange.py`；Blender 原圖位元組核對見下方的歷史 QA。`rebuild-continuous-capend.zip` 包含固定 SHA 原公開 baseline、STL、面域與新腳本，隔離解壓精確重建 NPZ／3MF／palette，不含私人圖片。原 `colorize_model.py` 與 `export_appearance.py` 僅保留歷史，不用於新版。3MF 保留原 float 座標，strict 讀入精確核對；臨時材色編輯往返及 Blender 改存重開另有 QA，不替代交付原幾何。

以固定版本的原始 PNG 做重渲染位元組核對。安裝套件後，從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/弘光科技大學/校本部/buildings/hku-a-administration" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 \
  -- sh -ec '
    blender -b --python-exit-code 1 --python render_continuous_capend.py
    blender -b --python-exit-code 1 --python verify_continuous_scene.py
'
```

現行預覽依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)校驗。

場景僅同步更新 source_mesh_sha256 以對應本次含兩面材質指派變更的 color-mesh.npz；原 scope 與全部其他原屬性、全部材質定義及幾何不變。原粗化實心 cap、未知建築後側中性、攝影日期未知及未實印等限制完整保留；新增端面明示同構件材料延續推論，非完整側面獨立照片證實。兩槽 palette.json 原 bytes 完全保留，既有槽名僅描述原前緣觀察，不代表新端面逐面直接實證。

本頁為現行說明；根 README.zh-TW.md 保留舊版本原文及原 bytes，僅作歷史記錄。


[STL](model.stl) · [逐面材色 3MF](appearance.3mf) · [Blender](scene.blend) · [現行校驗](CONTINUOUS-CAPEND-SHA256SUMS) · [縮圖校驗](display/preview-proof.json)。

[轉檔前的固定版 README（含完整舊版說明）](https://github.com/hplin50643/taiwan-buildings-3d/blob/c6283a5438d8ed7efa0740c5bc21a7ebff07b724/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%BC%98%E5%85%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hku-a-administration/README.md)。歷史 QA／凍結清單和舊校驗檔保留原樣，不對其舊證據重新簽認。

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%BC%98%E5%85%89%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hku-a-administration/README.md)。
