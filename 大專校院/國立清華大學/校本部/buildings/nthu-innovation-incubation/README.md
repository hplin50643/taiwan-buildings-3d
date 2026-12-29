# 國立清華大學｜創新育成中心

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

[<img src="../../../../../docs/display/table-thumbnails/1f1136ec3833857f3d5bc1a4.webp" alt="正面" width="240">](display/front.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7315a705aaed6b06533fc4d2.webp" alt="背面" width="240">](display/rear.webp)<br>背面，未確認的外牆與屋頂維持中性

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ac343f81e026424ed1e628ab.webp" alt="正立面" width="240">](display/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a2d98f6afc6935db7968cd00.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e2c089e5b6c35766922740a1.webp" alt="側面" width="240">](display/side.webp)<br>側面

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 本次高棟磚框淺內返補色

本版僅新增4個原中性完整三角：上部左右磚框的淺內返 x=±61.75、y=14.5..16、z=38..101，延用既有磚色 `#B7866D`。重新親看九典官方湖側完整照片，磚框內返屬同一可見磚系統；原模型1.5mm淺深及框比例仍為近似，同構件延伸不代表精密照片註冊或2026現況。拍攝日期仍未知，照片只作私人研究、不收入包。

原8,666面／4,293頂點、座標與面序保持；其餘8,662面材質不變，含原14個前向彩面與後續2個淺簷底磚面。新建置以build_current.py為基底保留這16面，不退回歷史14面。僅淺內返，不延深幕牆、玻璃、彩色葉片、屋頂、低翼或未知側後。未切三角、未加分界，未實體試印。

本版稽核 `appearance/qa-continuous-walls/`；舊qa與下方範圍為歷史紀錄，現版20彩面（磚18、低翼灰2）。由模型根目錄執行現行重建 `python appearance/source/build_continuous_walls.py`；交換 `python appearance/source/verify_continuous_exchange.py`；五原視角／場景 `blender -b --python appearance/source/render_continuous_walls.py`；回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。舊build_appearance.py與build_current.py均不是本版重建入口；保留作歷史基底。ZIP無第三方照片。

## 原版歷史說明（下方統計為前版；本次只新增四個磚框淺內返面）

[查看模型預覽](#模型預覽)。

## 湖側磚框與低翼簷前臉限域配色（2026-10-22）

[五視角、來源與限制](appearance/README.md) · [彩色3MF](appearance/nthu-innovation-incubation-appearance.3mf) · [可編輯Blender](appearance/scene.blend)


僅高棟湖側暖磚框前臉12個完整原面及低翼深灰簷前臉2面，合計1263.87546mm²；其他8652面中性。全頂點有限平面域、前向法向選面，不切面、不為填補磚框缺口擴染。內側窄框、玻璃、彩色葉片、草頂、水平簷面、側背與未知區均中性；不是全棟材質復原。九典三張完工照拍攝日期未知：EXIF三日期空，XMP2012為工具版本，作品2011–2016與URL2024/11均非拍攝日，不稱2026現況。未校準目視代理，原8666面座標／面序／STL與歷史QA不變、不增套。兩翼深度與低層邊界等原近似仍保留；鄰棟不納入，未實體試印，照片不分發。


第七批公開外觀近似模型，並非測繪成果。每件獨立比例，150.00 × 140.00 × 103.00mm，最長150mm含底座。全校尚未完成。

## 來源與觀察
[官方建築導覽](https://www.bioarch.com.tw/work/清華大學創新育成中心/)；2026-10-13檢視來源實際像素。

已實看九典聯合建築師事務所6張完工外觀及公開院落/屋頂景觀照片。2011–2016作品。保留後側9層主樓、前側3層低翼、院落間距、低翼外斜玻璃及深檐、主樓湖側大凹框、路側逐格直立遮陽與下層錯落長葉片。

來源照片僅列連結，不放入成果、不重新發布：
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%871-18.jpg
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%872-17.jpg
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%873-15.jpg
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%874-14.jpg
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%875-13.jpg
- https://www.bioarch.com.tw/storage/2024/11/%E6%8A%95%E5%BD%B1%E7%89%876-11.jpg

## 近似與缺口
本件僅創新育成中心，鄰棟清華實驗室與台積館、跨棟空橋不納入。兩翼與連接邊完整深度按外觀估計，非精確平面。院落中局部細薄跨頂架省略；兩端低層邊界、植栽遮住的地面層簡化，屋頂以實心平蓋替代植栽及設備。原遮陽片具有局部L形、顏色及更密分格，本件減量加粗成矩形片，無透明材質。

僅公開訪客可見外觀，無室內、地下、敏感設備或安全配置。未下載、擷取或反編譯官方Unity或任何原始3D模型。官方3D場景沒有逐面檢視，不能視為未見部位已獲證實。

## 檔案
- `build_model.py`：可攜參數化來源。
- `model.stl` / `model.obj`：單一連通、封閉實體，單位mm；不預挖內腔。
- `scene.blend`：實際STL的可編輯三角網格與相機，不是BIM或保留布林歷史的場景。
- 單色 STL 幾何檢查（非現行彩色展示）：`previews/front.png`、`rear.png`、`elevation.png`：實際STL預覽，已看像素。正背為顯示方向，不是實測方位。
- `validation.json`：原檔法線、邊與頂點流形、正體積、單一表面、重建及Blend/STL一致等16項通過。
- `check_layers.py` / `layer-check.json`：0.2mm幾何截面與0.8mm XY薄特徵篩查。

## 列印起點與支撐
底座向下，保持150mm尺寸。可從0.4mm噴嘴、0.2mm層高、3道外牆、15–20%填充起始，但不是測試完成的參數。

前低翼外斜幕牆、屋簷約數mm懸挑與每列遮陽片底部，需在切片器評估局部支撐；不保證0.4mm噴嘴可直接無支撐完成。斜窗格1.4mm、上層葉片1.4mm、低層葉片1.3mm，皆與背面實體融合。

薄特徵：修正側窗切割斜面轉角造成的窄尖條後，515個0.2mm截面全閉合，0.8mm XY篩查零警戒；葉片下緣與斜檐的橋接不由此篩查保證。

## 驗證範圍
16項網格驗證通過；原始STL法線與繞向相符，所有邊連接兩面、頂點環流形、單一連通表面且沒有分離內腔殼，正體積、z=0底面與150mm最大尺寸通過。乾淨暫存目錄重建STL的SHA-256相符，Blender幾何與STL一致；驗證不自動修原檔。

0.2mm間距共515個抽樣高度，所有輪廓閉合。端點數值聚合容差0.0001mm；首層0.100013mm以避共面。0.8mm XY形態開運算標示0層超過0.2mm²警戒，最大差異面積0.00594mm²，含義見薄特徵說明。

**未正式切片、未生成G-code、未實體試印。** 抽樣幾何截面不等於刀路、擠出、支撐或橋接驗證，亦不能證明全面三維壁厚或自相交完全不存在。

## 重建
Python 3.12與Blender 4.3.2+；所有程式從本檔目錄讀寫，不依賴製作端絕對路徑。

```sh
python -m pip install -r requirements.txt
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python check_layers.py
```


## 實際STL正背並排

`hash-manifest.json` 是單色版的歷史清冊，不校驗現行 README；現行展示及說明檔見 [SHA-256 清冊](display/SHA256SUMS)。

現行大圖用 [WebP 與原圖像素對照](display/archive-png.json) 校驗：在模型資料夾執行 `python display/verify_webp.py`（需 Pillow）。原彩色 PNG、原雜湊與舊說明均保留在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/336ce1843e6e4435f93ed1a5df7cc26434fb9596/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-innovation-incubation)。重繪請在暫存副本執行 `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_continuous_walls.py`，再加 `--replay-root /path/to/copy` 校對，不必把中間 PNG 放回主分支。
