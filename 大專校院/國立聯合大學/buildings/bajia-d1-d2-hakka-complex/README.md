# 八甲校區客家研究學院：D1 前棟＋D2 後棟

## 模型預覽


<table width="100%">
<thead>
<tr>
<th width="50%" align="center">

模型預覽

</th>
<th width="50%" align="center">

模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="50%" align="center">

[<img src="../../../../docs/display/table-thumbnails/4e1d3bade4ff1d44fdbb0e18.webp" alt="正面與前棟外階" width="240">](display/front.webp)<br>正面與前棟外階

</td>
<td width="50%" align="center">

[<img src="../../../../docs/display/table-thumbnails/f1d92bc120f69e150c7ee59d.webp" alt="背面（未知面保留中性）" width="240">](display/rear.webp)<br>背面（未知面保留中性）

</td>
</tr>
<tr>
<td width="50%" align="center">

[<img src="../../../../docs/display/table-thumbnails/4f5cf1131e4061c8981bed1f.webp" alt="正立面" width="240">](display/elevation.webp)<br>正立面

</td>
<td width="50%" align="center">

[<img src="../../../../docs/display/table-thumbnails/b0a29296acc4d4c17e1f0507.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
</tr>
</tbody>
</table>

## 現行八材質外觀


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nuud12-appearance.3mf) · [可編輯場景](appearance/scene.blend)

已見正面灰／奶油結構、既有獨立窗槽、綠色雨棚與光伏板。D2 走廊不當玻璃，D1 右端紅磚／奶油帶缺乏原面界而保守中性；不是完整實景配色還原。後側與未知屋頂中性。 D1 最低三階的踏面與正面階面共 12 面使用灰色；本次更新只整理展示，不改材質、原 STL 或歷史 QA。


依國立聯合大學官方照片與校區教學配置圖製作的建築辨識微縮模型。這是一個雙棟共底座的 STL，包含兩棟不同建築；不是新增第三棟，也不是精密測繪模型。


## 範圍與辨識特徵

- D1 客家研究學院前棟：前方較低的長條量體、退縮露台、寬外階梯、右端實牆與看板框；屋頂太陽能板以附著式浮雕表現。
- D2 客家研究學院後棟：後方較高的矩形框架廊道、高直立塔、前凸兩層門廳及雨棚。官方照片的「客家語言與傳播研究所」招牌用於身分核對；細字及招牌圖案未移植到模型。
- 已排除照片左後方「華語文學系」E3 及其他前景建物。

## 尺度與列印

- 外框 150 × 118 × 58 mm，底座厚 3 mm；STL 座標單位是毫米。
- 這是獨立展示微縮尺寸，各校舍模型不採全校共同尺度；不能直接按真實校區平面拼接。
- 建議 0.4 mm 噴嘴、0.16–0.20 mm 層高、3 層外壁、約 15% 填充，底座平放。
- 廊道凹口頂部、雨棚及突出樓板請在切片軟體檢查支撐；建議先檢查有機／樹狀支撐與局部支撐。細部橫向凹口不保證免支撐。
- 主要支柱至少約 1.6 mm，較細窗格約 0.8 mm。欄杆改為厚實低牆，太陽能板貼合屋頂，階梯使用實心承托。
- 未做實體試印；數位封閉網格通過不等於保證每台列印機都能成功。

## 不確定處

照片與教學配置圖可核對建築身分和主要外觀，不能量測真實尺寸。雙棟長寬、高度、間距與朝向取近似比例；坡地以階梯式台座概括。背面缺少清楚照片，因此保留簡化實牆，不杜撰精確窗數。未確定的背部連通關係未重建。低坡屋頂、設備、樓梯級數、窗格、雨棚與看板均為便於 FDM 列印的簡化，不是施工圖。

## 檔案與重建

- `model.stl`：兩棟與共底座已合併的可切片網格。
- `scene.blend`：由實際 STL 匯入的預覽場景；地板、燈光、相機僅供展示，不屬於列印模型。
- `build_model.py`：可調整尺寸與細節的生成程式，使用 trimesh／manifold3d。
- `render_preview.py`：Blender 4.x 背景模式預覽程式。
- `manifest.json`：D1／D2 名稱及簡化範圍。
- `validation.json`：針對本版 STL 的封閉性、連通性、尺寸與 SHA-256 檢查。
- `validate_model.py`、`requirements.txt`：重現驗證所需工具。

重建：安裝 requirements.txt 後，執行 `python build_model.py`；驗證執行 `python validate_model.py model.stl --output validation.json`；預覽執行 `blender -b -t 6 -P render_preview.py`。上方彩色預覽由現行八材質場景渲染，沿用相同 STL 幾何，未增添僅出現在圖片裡的建築細節。

## 官方參考來源

核對日期：2026-10-11。

- [客家研究學院官方相簿](https://secretary.nuu.edu.tw/p/132-1003-1095.php?Lang=zh-tw)：照片 1／3 主要核對 D2；照片 4–7 核對 D1。
- [D2 原圖 1](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/95/1095/gallery_1095_9536606_25626.jpg)
- [D2 原圖 3](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/95/1095/gallery_1095_3453345_25626.jpg)
- [D1 原圖 4](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/95/1095/gallery_1095_5846559_25626.jpg)
- [校區教學單位配置圖](https://www.nuu.edu.tw/var/file/0/1000/img/40/163985962.jpg)
- [D1／D2 前後棟名稱來源](https://nss.nuu.edu.tw/p/412-1037-5747.php)
- [2026 招生公告使用前後棟名稱](https://doct.nuu.edu.tw/p/406-1062-78995,r1682.php)

原始照片僅用於研究，未隨本模型重製；以上參考來源及校方標誌的權利仍屬原權利人。本模型不是校方官方模型，亦不宣稱取得校方授權或照片再利用授權。

現行大圖可用 [WebP 與原圖像素對照](display/archive-png.json) 校驗。在模型資料夾執行 `python display/verify_webp.py`（需 Pillow）。原四張彩色 PNG 與舊校驗表保留在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/2c24834a4717b0a77e19ec7304d42fff277236ce/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/bajia-d1-d2-hakka-complex)，不再放在主分支。重繪請在暫存副本執行 `blender -b -t 4 --python-exit-code 1 -P appearance/source/render_current.py`，再以 `--replay-root /path/to/copy` 校對。
