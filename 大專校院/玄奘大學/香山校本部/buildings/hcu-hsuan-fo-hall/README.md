# 玄奘大學慈恩精舍選佛場

## 模型預覽

<table width="100%">
<thead>
<tr>
<th width="33.33%"></th>
<th width="33.33%"></th>
<th width="33.33%"></th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/b31581a7ea3749da727f246d.webp" alt="東南實mesh" width="240">](previews/front.webp)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/0ab2d47ea069d7a6cb24f5b9.webp" alt="西北、北共享通廊外緣為鄰棟省略邊界，沒有新增柱" width="240">](previews/rear.webp)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/24edfbf02988d0087f581fc3.webp" alt="東立面" width="240">](previews/elevation.webp)

</td>
</tr>
<tr>
<td width="33.33%">

東南整體

</td>
<td width="33.33%">

西北／北通廊截斷

</td>
<td width="33.33%">

東立面

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/cbb88acc14dc5042a41e21d3.webp" alt="鳥瞰；北外緣截斷" width="240">](previews/top.webp)

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/91271accf345942699386f7d.webp" alt="西端兩小百葉與南側" width="240">](previews/left_oblique.webp)

</td>
<td width="33.33%"></td>
</tr>
<tr>
<td width="33.33%">

鳥瞰

</td>
<td width="33.33%">

西南整體

</td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

**2025論文所示整修完工單棟外觀近似；非測繪、非2026現況認證。** 場域：玄奘大學香山校本部旁慈恩精舍／玄奘文教園區；2025-05-07啟用，照片原拍日期未知。

單層長矩形、沿東西長向的低雙坡頂、木色上段／灰下牆、東玻璃入口與寬石階、東南黑格透明低挑簷、南長窗與側門、坡道欄、西兩個小百葉、北平板置物櫃和同軸側口。入口保留部分開啟負空間；門開啟狀態是展示近似。

## 邊界與近似
北共享通廊只含本棟界面及可見格架／地板，**在另一棟邊界截斷，外沿沒有虛構獨立柱**；這是單棟展示截斷，不代表現實的自由懸臂或結構分析。另棟開山堂、寮房、紀念碑、草坡／樹與整個園區不納入。西面未補成一圈玻璃罩。模型底板是有限展示地面，不是地籍或地形測量。

尺寸221 ×126 ×57 mm為模型毫米，無可靠實物比例尺。屋坡、櫃扇／格架／窗格／階數、坡道尺寸均照片比例估值。入口題字、細木紋、櫃內、排水燈具、隱藏構造、佛像與室內陳設省略；不能聲稱完整室內復原。未知p34平面沒有用來推幾何。

## 檔案
- `scene.blend`：可編輯三角網格、6材質、相機與燈光。
- `model.3mf`：同一毫米mesh、逐面多色與RGBA；不是耗材設定。玻璃灰藍alpha 95/255，檢視器支援可能不同。
- `model.stl`：相同實片與框架，**STL沒有顏色或透明度**，不能把透光片當不存在的幾何。
- 五張 `previews/*.webp` 為 1200 × 1200 無失真原尺寸渲染，與原 PNG 的 RGBA 像素一致；點縮圖可開啟。不是 AI 概念圖。
- 來源、許可、`QA.md`、重建與驗證腳本及[本版 SHA256SUMS](SHA256SUMS)。學校和校區的總表是歷史彙整，並非本版校驗。

## 製造限制
未實印、不宣稱免支撐。透光片名義厚0.9 mm不是全模型最薄保證；屋脊、坡屋沿與斜撐近切層有真實薄尖失敗，見QA。長簷、北截斷通廊、主屋頂與中空室內需要支撐／拆件及設備評估。不能把虛構柱塞入來規避支撐。

## 重建
```sh
python -m pip install -r requirements.txt
python run_all_checks.py --rebuild-dir /tmp/hcu-hsuan-fo-hall-new-rebuild --blender blender
```
輸出重建目錄必須不存在；核心四檔逐位元組比較，另在暫存目錄重繪五個視角，與現行 WebP 比對解碼後的 RGBA 像素；PNG 中間檔不留在交付目錄。原 PNG 與原檔校驗可在[原始版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/267ee88fea422b2ea39e2f18e8cadd18033f2615/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E7%8E%84%E5%A5%98%E5%A4%A7%E5%AD%B8/%E9%A6%99%E5%B1%B1%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hcu-hsuan-fo-hall)追溯。物件是合併且連通的可編輯三角網格，不是分層BIM或參數化施工圖。
