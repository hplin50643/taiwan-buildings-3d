# 國立聯合大學｜二坪山 M5 第五宿舍（恕先樓）

## 模型預覽


### 側背面與屋頂補色版

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

前斜視

</th>
<th width="33.33%" align="center">

後斜視

</th>
<th width="33.33%" align="center">

正立面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/front.webp" alt="補色版前斜視" width="240">](appearance/extended/previews/front.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/rear.webp" alt="補色版後斜視" width="240">](appearance/extended/previews/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="appearance/extended/previews/elevation.webp" alt="補色版正立面" width="240">](appearance/extended/previews/elevation.webp)

</td>
</tr>
</tbody>
</table>

[彩色 3MF](appearance/extended/model.3mf) · [可編輯 Blender](appearance/extended/scene.blend) · [補色依據與推定範圍](appearance/extended/README.md) · [逐材質面數](appearance/extended/materials.json)

### 原版預覽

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

[<img src="../../../../docs/display/table-thumbnails/7f0bbb7ead4eb68f5ab2ddb8.webp" alt="正面" width="240">](display/front.webp)<br>正面與來源支持區域

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/9e0761e5e49c419fbfd33ba8.webp" alt="背面" width="240">](display/rear.webp)<br>背牆中性／棚頂保守銀灰代理

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/1db95c50ab34e4b8d20b7cd3.webp" alt="正立面" width="240">](display/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/d619080c24734415f64528f0.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 現行7材質外觀


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nuum5-appearance.3mf) · [可編輯場景](appearance/scene.blend)

來源支持的暖米立面、淡色百葉與圓柱、離散玻璃及深藍灰角覆板；右段同系統材質有界延伸，棚頂銀灰代理不宣稱 PV。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。


這是依公開官方外觀照片製作的近似建築微縮模型，供觀賞及 FDM 列印。不是校方工程圖、實測復原或統一校園比例。只含外殼造型，不含房間、住戶、門禁、設備配置或第三方照片。

## 身分與範圍
現行二坪山地圖及官方照片入口牌均為 M5／第五宿舍。校史舊表稱 M6 第三女生宿舍（恕先樓），是同一歷史名稱的代碼變更，不是八甲 M6。

## 尺寸與造型
- 最長邊 150 mm，實際 XYZ 尺寸：150.00 × 94.00 × 73.40 mm（含底座）。
- 單一連通、水密外邊界；實體建築量體與底座相連，不是需要拼合的散件。
- 正面朝 -Y、底座 Z=0；STL 本身沒有單位欄位，匯入時選毫米。
- 五層長向立面與交錯水平遮陽格柵
- 左側兩層高入口退縮、圓柱及入口前階梯
- 深色頂層轉角與屋頂低棚

## 估計與簡化
- 後牆、右側及整體進深未取得完整照片，採保守方整實體；不宣稱完整測繪。
- 建築總寬、窗間距與層高均由外觀估計；小格柵化為壁面浮雕。
- 模型入口圓柱與小格柵已加粗；不含鄰棟 M7 或居民個人物品。

所有模型的尺寸、深度、窗距與屋頂高差皆依外觀比例估計，並無量測尺度。簡化背面可由[現行彩色背面大圖](display/rear.webp)直接檢視。預覽色彩只屬材質；STL 不含色彩或貼圖。

## 列印建議
- 底座平放；建議 0.4 mm 噴嘴、0.16–0.20 mm 層高、3 道外牆、10–18% 填充。
- 最小特徵：主柱直徑 5.2 mm；屋頂棚板厚 1.4 mm、柱寬 1.5 mm；窗框局部 0.85 mm、附壁格柵凹槽 0.5 mm。
- 支撐：入口懸挑門廊約 25 mm 高，屋頂棚下約 3.5 mm 空隙；建議僅從列印平台生成樹狀支撐，檢查棚板底面與入口後再列印。
- 此為 150 mm 獨立微縮件，不建議等比縮小至 100 mm 以下；細節會低於常見噴嘴的可靠表現。
- 實心在此指封閉可切片的量體，不要求 100% 填充。未進行實體試印或切片器驗證；請自行檢查支撐、首層與機台公差。

## 隨附檔案與重建
- model.stl：毫米列印網格
- scene.blend：可編輯 Blender 網格、材質、相機；模型為實際 STL 匯入，非額外裝飾版
- build_model.py：原始參數化造型程式；所有可列印幾何可由此重建
- render_preview.py：由 STL 直接渲染 front.png / rear.png，並儲存 Blender 場景
- requirements.txt：Python 依賴版本
- validate_model.py、validation.json：原始 STL 法向、邊、頂點連結、水密性、連通數、內腔殼等檢查
- rebuild-check.json：再次重建後的 SHA-256 一致性
- blender-geometry-check.json：STL 與 Blender 全部三角面座標一致性
- evidence.json：完整外觀圖說、網址、身份和估計說明
- SHA256SUMS：所有公開檔案雜湊

在獨立 Python 環境執行：

    pip install -r requirements.txt
    python build_model.py
    python validate_model.py model.stl --output validation.json
    blender -b -t 4 -P render_preview.py

建議 Blender 4.x。Python 使用 numpy、trimesh、manifold3d、scipy。重建不依賴原作者資料夾或網路照片。數位檢查通過並不等於實體試印成功。

## 公開來源
查核日：2026-10-11。照片版權歸原權利人；本包不重製參考照片。
- 現行校園地圖與代碼：https://www.nuu.edu.tw/p/426-1000-10.php?Lang=zh-tw
- 官方外觀相簿：https://secretary.nuu.edu.tw/p/132-1003-1113.php?Lang=zh-tw
- 歷史名稱／建物清冊（歷史資料）：https://nuuarchives.nuu.edu.tw/p/16-1097-27990.php?Lang=zh-tw
- 補充整段正立面與入口外觀；僅外觀照片：https://dorm.nuu.edu.tw/p/405-1101-44751,c5638.php

現行大圖可用 [WebP 與原圖像素對照](display/archive-png.json) 校驗。在模型資料夾執行 `python display/verify_webp.py`（需 Pillow）。原四張彩色 PNG 與舊校驗表保留在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/cee21249da9e9b4e59d5e109fc2707ccd18dbec5/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/erping-m5-shuxian-dorm)，不再放在主分支。重繪請先在暫存副本建立 `appearance/previews`，再執行 `blender -b -t 4 --python-exit-code 1 -P appearance/source/render_appearance.py`，再以 `--replay-root /path/to/copy` 校對。
