# 臺灣地標｜故宮南院主館與至美橋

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

### 彩色模型預覽

十張都是現行局部補色模型的實際渲染。側背、屋面及為列印填實的橋底仍維持中性；不代表實際灰色。點圖可開啟 1200 × 900 無損 WebP。

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
<th width="33.33%" align="center">

視角

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../docs/display/catalog/413f2d90f824fc3109e82f57-640.webp" alt="正面斜視" width="240">](display/preview.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="背面斜視" width="240">](display/rear.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正立面" width="240">](display/front.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

正面斜視

</td>
<td width="33.33%" align="center">

背面斜視

</td>
<td width="33.33%" align="center">

正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/back-640.webp" alt="背立面" width="240">](display/back.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/west-640.webp" alt="西側" width="240">](display/west.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/east-640.webp" alt="東側" width="240">](display/east.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

背立面

</td>
<td width="33.33%" align="center">

西側

</td>
<td width="33.33%" align="center">

東側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/top-640.webp" alt="頂視" width="240">](display/top.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="前凹窗近景" width="240">](display/entry-detail.webp)

</td>
<td width="33.33%" align="center">

[<img src="display/corridor-detail-640.webp" alt="近入口曲牆" width="240">](display/corridor-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%" align="center">

頂視

</td>
<td width="33.33%" align="center">

前凹窗近景

</td>
<td width="33.33%" align="center">

近入口曲牆

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="至美橋既有構件" width="240">](display/roof-detail.webp)

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
<tr>
<td width="33.33%" align="center">

至美橋既有構件

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 材質範圍與限制

保留原 29422 三角面、全部頂點與原比例；不新增圓盤、玻璃格、二館、橋底、人物或園區。原分析曲線量體與加粗框架為照片判讀概化，不因補色成為實測CAD。

- 近入口墨韻量體外向壁局部炭灰；不是整棟黑色，也不描造原模型欠缺的數萬片圓盤。
- 原入口框的垂直外皮及內返面深灰，已有入口凹底灰綠不透明外觀；不建假透明室內。不可對位頂面及入口原後板（y=7）中性，不把整個門框實體的背面自動染深灰。
- 近入口飛白曲牆外向側限定灰綠，原可分前框／橫梃銀灰。採原 primitive 表面辨識：墨韻側面 path samples 78–104、飛白外側 100–129、前框104／111／118／125；完整原面與法線共同匹配，不以大bounding box或重心切出假斜塊。
- **有色區與中性區交界是本次來源可核範圍的截止，不是宣稱現場在該線換漆或換材。** 內向壁、背側曲牆及大屋頂未證面中性，未細分的相交體與無法唯一對位部分不硬補色。
- 既有至美橋弧架、吊件、內欄及向上deck採保守灰族。橋下為原列印簡化填實支撐，保持中性、不新挖空，也不把填實面稱真實橋底外觀。灰族不是經校準的橋鋼塗料色號。
- 日照入口照作局部材質依據；夜照／日出只支持形狀與位置，不採黃燈窗或金屋皮。官方橋夕照只支持結構，不直接取夕陽色。2016刊物／2025相簿為來源期間，不當各張精確拍攝日。

## 格式與重建

[STL](model.stl) · [彩色 3MF](appearance.3mf) · [Blender](scene.blend) · [校驗範圍](CHECKSUM-SCOPE.md)

原 `model.stl`、`build_model.py` bytes不變；原包沒有OBJ。原單材 `scene.blend` 私人保留 original-remote 稽核副本，公開同名 scene 更新為實際shader。STL不含彩色；新 `appearance.3mf` 有六種逐面基本材質，`color-mesh.npz` 保原三角座標。六色外觀不是已驗證四色／多耗材切片專案；未實際列印、未執行切片器驗證。

```sh
python -m pip install -r color-requirements.txt
python build_model.py
python colorize_model.py
python export_appearance.py
python validate_color.py
blender -b -t 3 --python render_color.py
blender -b --python-exit-code 1 --python verify_color_scene.py
```

沿原requirements與Blender4.3.2，原表面材域辨識另需 rtree。臨時 primitive 只作既有面辨識，不加入任何輸出幾何；原 simplify(.004) 容差下用0.012 mm距離核對，不代表真實建築精度。隔離重建保留不刪。新QA見 COLOR-FORMAT-GEOMETRY-QA、SCENE-QA、DELIVERY-QA、SOURCE-VISUAL-QA；七全景完整邊界、三細景刻意局部構圖。舊版證據與原始模型檔案的校驗範圍分開；重繪請在副本執行，產生的 PNG 是暫存。

## 來源與權利

- [建築師雜誌日照入口](https://www.twarchitect.org.tw/web2015/wp-content/uploads/2016/08/201608a1-3.jpg)
- [建築師雜誌夜景](https://www.twarchitect.org.tw/web2015/wp-content/uploads/2016/08/201608a1-1.jpg)與[日出屋面](https://www.twarchitect.org.tw/web2015/wp-content/uploads/2016/08/201608a1-2.jpg)僅形體佐證
- [故宮南院官方整體照](https://south.npm.gov.tw/uploads/Info-pic-00.jpg)與[官方橋照](https://south.npm.gov.tw/uploads/Info-pic-01.jpg)

來源hash及角色見 COLOR-SOURCE-REGISTER.json。官網與專業刊物公開不等於 CC 或商用再授權；原照私人保存、不隨模型公開、不貼圖，也不以儲存庫license再授權。模型不保證商用權利已清。本次僅建築外觀。

## 列印限制

模型約 150 × 150 × 26.84 mm，含 3 mm 平底底座，尺寸為模型幾何而非實景。橋拱、吊桿上緣及局部入口外框可能需要支撐；搬運只握底座。未切片、實體試印或測試機械強度，封閉網格不代表任何列印機可直接使用。
