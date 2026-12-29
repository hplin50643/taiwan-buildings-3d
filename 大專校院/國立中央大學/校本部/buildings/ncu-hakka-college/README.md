# 國立中央大學客家學院大樓｜150 mm 外觀模型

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

[<img src="../../../../../docs/display/table-thumbnails/6e73a3ebe133c4347e1210ec.webp" alt="彩色斜前" width="240">](appearance/front.webp)<br>彩色斜前

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8168e90a89d9135c53a9896c.webp" alt="近來源角度" width="240">](appearance/source-angle.webp)<br>近來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/289091d2645ecd2838ec9b2c.webp" alt="正面" width="240">](appearance/elevation.webp)<br>正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/024d41e2b24fdbb1ccc9ff0e.webp" alt="背面（未知中性）" width="240">](appearance/rear.webp)<br>背面（未知中性）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7aece1b0d31dedd9d27b84fb.webp" alt="上視" width="240">](appearance/top.webp)<br>上視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看無失真大圖。五張皆由目前彩色模型重繪核對；上廊地板及未知背面維持中性。

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend)

### 照片近似彩色預覽

依校方HSB與承包商客家學院實照：低飽和紅褐磚面、米白既有山牆／框簷、灰藍原窗背與灰褐既有坡屋頂。未知背面／大平屋頂中性；同工程光電大樓照片的白格陣及藍玻璃不套本棟。


原三張中性校驗預覽、STL／OBJ／scene.blend、幾何尺寸與首頁代表圖不變；學校與校區圖鑑改用同角度的最新版 WebP。照片日期不明，不把工程2011日期或其他Commons2012日期當本照片拍攝日；詳[配色來源與重建限制](APPEARANCE.md)。

此為公開外觀資料研究模型，非測繪、施工或正式切片檔。每棟獨立縮尺，含底座最長150 mm，不能直接當作同一比例校園拼圖。本檔尺寸約 150 × 132 × 113 mm。

## 保留的識別特徵
- 七層高翼、低層轉折翼與端部屋頂塔
- 院落前方客家山牆小屋及連接柱廊
- 高翼上層框架、水平小簷、端塔突出平台與坡屋頂

## 證據與簡化
- 多角度可見湖側及庭院側，背側、低翼深度與屋頂平面仍估算；背向素面。
- 傳統山牆以粗化雙坡/脊頂凸塊表示，沒有聲稱雕飾、瓦片、題字精確復刻。
- 庭院小屋之實際間隔/相連位置為目測近似，整體以底座融合為一件，非可拆單棟測繪。
- 照片主要2011工程作品與2012湖側，不聲稱2026全面現況。

全部來源及照片/設計圖區分見 sources.json。來源原照片、PDF、內部對照圖不隨模型發布。照片年代不同，不聲稱完整2026現況。

## 檔案與重建
- model.stl：單一連通列印實體，單位毫米
- scene.blend：由交付STL匯入的可編輯網格（不是參數化BIM）；預覽材質只供展示
- build_model.py：可攜參數化量體來源，無需來源照片即可重建
- previews/front.png、rear.png、elevation.png：從實際STL渲染，不是設計效果圖；名稱為相機視角，非精確方位

使用 Python 3.12，依 requirements.txt 準備相依套件，Blender 4.3.2。

    python build_model.py
    blender -b -t 2 -P render_preview.py
    python validate_model.py
    python check_layers.py
    python check_thin_features.py

## 幾何檢查及列印限制
原始STL法線與繞序一致、水密、每邊兩面、頂點鏈單環、單連通表面、無分離內腔殼、正體積、乾淨重建同SHA-256、已存Blender/STL三角幾何一致，詳 validation.json（passed=True）。

0.2 mm幾何截面共 565 層，全部閉合=True。另以1 mm間距檢查0.8 mm XY形態開運算薄特徵，0 層損失面積超過1%；尖角也會被計入，見 thin-feature-check.json。這不是全域壁厚保證，也不是正式切片或試印。

底座平放。小屋簷口、塔頂坡屋頂、院落連廊及平台可能需要局部支撐。建議先以0.4 mm噴嘴、0.2 mm層高在實際切片軟體檢查外壁、橋接、支撐可移除性與底板附著，再決定列印設定。小窗框、曲面尖端與薄簷口可能不完整重現；不得將幾何通過寫成「免支撐、保證可印」。

[SHA256SUMS](SHA256SUMS) 含現行檔案雜湊；另見[展示圖重繪校驗](CHECKSUM-SCOPE.md)。尚未實體試印。此為全校持續研究中的一件，不代表全校完成。

## 原建築設計者
吳瑞榮建築師事務所，依承造商工程實績。

## 檔案下載與實際模型預覽

[STL](model.stl) · [可編輯 Blender](scene.blend) · [Python 來源](build_model.py) · [完整驗證](validation.json) · [來源](sources.json)


以上展示為交付彩色外觀模型的渲染；rear所示未知背側簡化，不代表有同視角實景佐證。相機視角不是精確地理方位。

## 截面數值方法修訂與補查

本發布包已直接採用canonical-edge-v2薄篩工具與結果，固定共邊插值方向，要求節點度數2、閉環及各Polygon有效，再做1 mm間距的0.8 mm XY開運算。舊版可能因共邊端點分開計算後取整而漏環，不能沿用舊面積值。這項修正不改STL、Blender或重建來源；真實薄特徵警示照常保留。

另以0.2 mm間距逐層補查閉環及Polygon有效性，共 565 層通過，見[有效性報告](contour-validity-check.json)與[可攜檢查程式](check_contour_validity.py)。這項較密補查沒有做薄篩開運算；薄篩採樣間距仍是1 mm。兩者都不是正式切片、試印或全域壁厚保證。


## 2026-11-13 上廊地板撤除誤用屋頂色
本次實取並實看校方庭院照：https://love.adm.ncu.edu.tw/NCU_counsel/NCU-barrier-free/images/HSB/1.jpg ，可區別低翼上廊與前方坡屋小屋；不能由此證實上廊地板實際色。承包商舊專案頁本次404，未聲稱重新實看。拍攝日期未知，非2026現況。
原低翼gallery cut的z29水平地板是一個20面完整連通共面域，原16面明示未知0、4面被前小屋centroid屋頂選色盒誤套灰褐屋面4。本次只撤該4面為原未知0，使完整域一致；不把未見地板塗白、不撤真坡屋面，不新增色材、不改幾何。原6材值、其餘2418面、1183頂點/2422面及transform保持。原cut可能也切到相交gable組件，完整域只是原布林露出水平面，不聲稱等於實建完整廊道地板。原低翼深度、小屋間隔、屋面交會仍目測粗化，不修幾何或推定地板材質。
維持原五張 900×800、32 samples、單執行緒原生相機與照明，現行預覽以無失真 WebP 保留像素。原 scene、STL、OBJ、校驗預覽及首頁代表圖不變。歷史列印QA與有限例外保留，未實體試印；補色撤誤不是完整製造認證。SOURCE-QA是送審快照，最終判定在本次獨審與交付記錄。
