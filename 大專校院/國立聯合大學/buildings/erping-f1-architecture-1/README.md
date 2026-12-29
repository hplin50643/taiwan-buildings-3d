# F1 建築一館｜可列印外觀近似模型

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

[<img src="../../../../docs/display/table-thumbnails/c04fe6ed30f9e8c92b78b41c.webp" alt="正面與來源支持區域" width="240">](appearance/previews/front.webp)<br>正面與來源支持區域

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/4e8aea9eafa680c1ec2ec95b.webp" alt="背面（未確認外牆保持中性）" width="240">](appearance/previews/rear.webp)<br>背面（未確認外牆保持中性）

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/61e4a8a34f4493081b1c6e5a.webp" alt="正立面" width="240">](appearance/previews/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/30f7dd66d67328d47e134ddd.webp" alt="頂視" width="240">](appearance/previews/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 本次中央入口雨庇兩端淡灰延伸（推估）

將既有中央入口雨庇兩側垂直短端共 4 個原三角，延續已發布前帶的淡灰材 2。原 709 個著色面及所有未變更理由保留，特別保留 1408／1409 前帶及其 `bounded_F1_central_canopy_front_pale_background` 原理由，不倒退至舊分類器。原 1,524 面／764 點、七色表、STL 位元、座標與面序不變。現中性 811、混凝土灰 314、淡框 287、青綠代理 32、暗屋緣 2、附屋灰 70、商店窗代理 8。

僅 x=0 的 1411／1413 與 x=16 的 1418／1420，限定 y=−22.5…−14、z=19…21 mm；每側完整原矩形面積 17 mm²。雨庇頂底、左附屋青綠斜頂、商店招牌、門框、臺階與其他側背牆不變，不切面或增面。

本輪親看官方正面和斜面兩張照片，入口小雨庇前帶與側上緣灰白，頂部深暗／風化。**真雨庇是內凹頂盤與邊牆，原模型卻是 2 mm 實板**；兩端僅沿該原簡化量體作同構件色推估，不稱還原真實雨庇結構，不把頂部髒污延到側面，亦不烘入陰影。原中央入口斜坡被簡化為階梯的限制保留，不修復幾何。照片 EXIF 指向 2025-02-28，日期時區未獨立核實，非 2026 現況；未實體試印。原公開來源限度及七色代理意義保留，照片只私人研究，不入公開包。

新版 QA 在 `appearance/qa-continuous-walls/`，歷史 QA 留存，更新 `PUBLIC-MODEL-SHA256SUMS`。重建 `python appearance/source/build_continuous_walls.py`（沿用 `build_current.py` 保護既有前帶）；交換驗證 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景驗證 `blender -b --python appearance/source/verify_continuous_scene.py`。請在暫存副本執行以上重建／渲染命令，不要覆蓋現行校驗。ZIP 含原 STL、原建模程式與必要歷史分類器，不含照片。

## 前版說明與保留限制

## 7 材質外觀版（2026-10-21）


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nuuf1-appearance.3mf) · [可編輯場景](appearance/scene.blend)

依官方正面與斜面照片限定灰混凝土、淡窗凸框、青綠窗凹背與附屋斜頂；中央高窗是玻璃和不透明板混合的代理色，招牌留白、未知側背與平屋頂中性。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。原單色正面（歷史檔案留存，不作本頁預覽）／原單色背面（歷史檔案留存，不作本頁預覽）


二坪山校區，官方相簿照片比對版。這是照片辨識後獨立建模的外觀小模型，並非建築測量、竣工圖或精確復原。

## 檔案

- `model.stl`：毫米單位的可列印網格，底座一體成形。
- `scene.blend`：由該 STL 匯入的預覽場景；棚架、窗格及階梯都存在於 STL，非渲染貼圖。
- `build_model.py`：幾何原始碼；`requirements.txt`：Python 套件。
- `render_preview.py`：Blender 預覽程式；`previews/front.png`、`previews/rear.png`：實際 STL 正／背面圖。
- `validate_model.py`、`validation.json`：網格檢查程式及結果。
- `evidence.json`：參考照片標題、官方來源網址與證據限制。


## 辨識特徵

不對稱立面、左側六段水平窄窗及短豎肋、中央兩層直立窗框、右側底層店面及橫長招牌帶、左前低矮斜頂附屋。未製作便利商店商標文字；未納入右後方 H1 高樓或左側 F2。

## 比例與不確定處

含底座外尺寸約 150 × 80 × 93.8 mm，最長邊 150 mm。每棟各自縮放方便列印，與其他校舍並非共同縮尺。

平頂與背面、館體深度為推估；照片未確認的背面及狹側不增造窗戶。

照片被樹木或其他建築遮蔽的細部沒有足夠資訊，未以虛構設備、窗洞或新附樓補齊。基地高程、階梯級數與實際長寬高皆為近似。屋頂及側後仍需要現況補照才能提高精度。

## FDM 列印建議

- 以平底朝下；建議 0.4 mm 噴嘴、0.16–0.20 mm 層高、3 道外壁。
- 窗框立肋最小約 1.2 mm；淺溝約 0.65–0.7 mm。
- 門廊、屋簷及太陽能棚下方有懸空和跨距，請於切片軟體檢視支撐與橋接；建議手動支撐並檢查拆除空間。
- 不建議直接縮小，細格柵與凹刻可能消失。
- 尚未實體試印。封閉網格及單一連通檢查不代表所有列印機都可免支撐成功。

## 重建

安裝 `requirements.txt` 後執行 `python build_model.py`。檢查方式為 `python validate_model.py model.stl --longest-edge 150 --output validation.json`。Blender 4.x 執行 `blender -b -P render_preview.py` 可重建預覽與場景。

## 官方參考

- [設計學院館舍相簿](https://secretary.nuu.edu.tw/p/132-1003-1100.php?Lang=zh-tw)
- [建築一館外觀 (1)](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_885303_26747.jpg)
- [建築一館外觀 (3)](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_604034_26747.jpg)

公開照片僅作研究引用，權利歸原權利人；套件不附原始照片，也不替任何來源授予授權。

點圖可開啟原尺寸無失真 WebP。
