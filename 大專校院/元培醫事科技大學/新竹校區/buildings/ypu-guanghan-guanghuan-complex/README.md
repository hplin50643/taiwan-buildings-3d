# 光瀚圖書資訊大樓／光寰樓連體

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

[<img src="../../../../../docs/display/table-thumbnails/21f4eb39ebc2cdbe3a4664e1.webp" alt="內院正面" width="240">](appearance/front.webp)<br>內院正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/bbf95f527509052fc5f86db8.webp" alt="斜視" width="240">](appearance/source-angle.webp)<br>斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/710582aefcd95c8664137afd.webp" alt="立面" width="240">](appearance/elevation.webp)<br>立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/3cf0c0fd505d12742e5fb266.webp" alt="背向" width="240">](appearance/rear.webp)<br>背向

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/edf04db35f613adaf34ca090.webp" alt="左側" width="240">](appearance/left.webp)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/03e0dab32403159056320fa5.webp" alt="右側" width="240">](appearance/right.webp)<br>右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c0dbd955d57386d778b6e755.webp" alt="上視" width="240">](appearance/top.webp)<br>上視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看無失真大圖。下載：[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend)。


### 完整外牆同族延伸補色 v2（原幾何不變）

本輪親看校方60週年「時光走廊」標示「2007光寰與光瀚樓」照片，依原構件與內院已彩材料，將完整L／H外牆、入口側牆、垂直屋簷、樓梯核及橢圓端體背側延伸原米灰，L外弧既有凹窗背延伸原灰綠。這是同棟材料連續性推估，不是四面實照核對；原彩面及材料值完整保留。寬屋頂、人工基座／前院／坡地與未分界混合凹窗側面仍中性，不新增光電、窗或幾何。2022報告及舊內院JPEG本輪HTTP503，舊版讀圖紀錄不當本輪重讀證據。校史頁2007是項目標年，未明載攝影日；原2008年院訊目錄另記民國96年11月8日落成，不將來源頁日期與拍攝日期混為一談。


上述七張展示圖均來自最新入口階梯補色版；原工程 QA 圖、幾何／尺寸／STL／scene／配準矩陣不變。[同相機原版正面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%85%83%E5%9F%B9%E9%86%AB%E4%BA%8B%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%96%B0%E7%AB%B9%E6%A0%A1%E5%8D%80/buildings/ypu-guanghan-guanghuan-complex/appearance-review-v2/original-front.png)／[背面](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%85%83%E5%9F%B9%E9%86%AB%E4%BA%8B%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%96%B0%E7%AB%B9%E6%A0%A1%E5%8D%80/buildings/ypu-guanghan-guanghuan-complex/appearance-review-v2/original-rear.png)與[本輪審核](appearance-review-v2/)可對照。詳[來源與重建限制](APPEARANCE.md)。

依官方平面、跨年正射、校方正面與斜空照片自建的有界外觀近似。不是精準測繪或特定年份完整復原。


## 檔案與比例

- `model.stl`：毫米，含底座150×102×33.7mm，底座朝下。
- `scene.blend`：實際STL匯入的可編修網格；`build_model.py`與`plan-registration.json`為原創參數來源。
- 比例1.07mm/m僅用於本件近似；主屋面26m為照片比例試配值，工作範圍23–29m，高核30m亦非官方測高。
- 內院+4m、外弧灰基座與上升坡地為示意。LB1/B2存在有官方資料，但各段露出多少及地腳高差沒有精確量測。

## 來源與取捨

光瀚L1–4F及光寰H1/2/5F平面與正射分別作共座標診斷。H東雙弧、L西雙核、中央單核與入口凸弧均保留。平面配準原殘差保留，未以OSM邊線或視差位移強行裁切牆身。

2016、2024為影像內標記，PHOTO2018服務圖實際標2016；2022永續報告及2014刊物不是相片精確拍攝日。不同斜照的屋頂設備年代不一，本模型省略光電和細部設備，不宣稱同年屋頂現況。

可見五排窗依分區處理，入口玻璃以淺刻槽和加粗格間表達。H未知外弧及雙弧端細窗省略；已辨H前端寬橫窗與窄直窗保留。橢圓頂環有厚底，並非通透整棟孔。頂格架、柱根、梁與窄框為列印加厚簡化，不宜任意再縮小。來源原圖和PDF只供私人核對，不附公開包；見[sources.json](sources.json)。

## 列印與數位檢查

尚未實體試印。數位水密、截面和射線檢查不等於切片工具路徑或成品承載能力；頂格架、挑出部和局部根接需要另核支撐、方向與機台解析度，不保證無支撐可印。

作者數位檢查與64筆損失、763筆短弦及局部支承限制見[QA.md](QA.md)。已完成獨立核驗並獲主審接受本頁下列特定有限例外；遠端發布另查發布紀錄。舊拓撲失敗或薄唇候選均非可發布版本。


## 獨立數位審核與限定例外（2026-10-15）
[獨立摘要](independent-audit-summary.json)與[原WKT警告](independent-original-warning-evidence.json)保留原開運算，未以理想矩形替換。主審接受以下特定有限證據；這不等同實體試印、製造公差穩健或全域壁厚保證。原作者結果未覆寫。
- 169層280原Polygon全部侵蝕／opening存活且單核心；整層4層>1%，最大1.2947342328829632%。64是跨層截面樣本，不是64實物：H下帶4、H頂柱44（11×4）、L頂柱16（4×4）。
- H下帶最大損1.1922555934121286%、保留98.80774440658787%，真角0.41mm外5.688371813215142e−15mm²為數值殘差。H柱最大6.299505764280765%、保留93.70049423571923%，真角外0.0014502068757382166mm²／0.06462585229246004%；L柱最大6.186316997133069%、保留93.81368300286694%，真角外0.0001582327684632001mm²／0.007051371799336963%。角外餘量均在原邊0.005mm帶內，不能稱全純角零損。
- 指定原面法向下帶最小1.176965mm、柱1.4979972mm。柱底僅28.0031–76.1251%平面托接；H整梁11支承、L含西塔5支承，上梁跨空，不是全底支承。原physical_post_inventory的merged_west_tower全false與原FINAL記1不一致：獨驗L_post01實際與塔支承重疊2.243885mm²，原flag留作來源記錄不作拓撲結論。
- 全5028原三角×10點＝50280，1001法向短首段保留，最短0.0393813188145mm。有限局部鏈分類751純凸、250真凹凸混鏈；25筆按所有鏈真面法向求共同內向max-margin，不以長根選方向。第一連續根最小3.4437597256816823mm，24024條途中／出口後控制一致。原短段不可拿後牆或根長替換。
- 作者35196／763是子集。其原179仍1凸＋178混；較近的0.8mm局部鏈規則把其餘584中的12筆改採真混鏈，並不否定作者較寬1.5mm另有凸路。新增238中178凸／60混。共同內向dot最小僅5.505290975711844e−7，不能據此保證公差穩健。
- [原兩parity旗標](independent-parity-contact-evidence.json)保留：face486/488精確重心碰原邊界但前後solid angle均在實體內，並非出口。真正首段22.33203067392422／19.59489135920948mm；原0.367475042605／0.366463337347mm「air」其實仍在實體，不可沿用作真空隙。
- [4筆共面−X根](independent-coplanar-axis-evidence.json)原樣保留：面2350/2351/2356/2358的原長根在z32.4160003662塔頂沿表面，±z擾動後不同，不能當穩健內部連續根，更不能只取下移長值。
- [另驗實柱連接](independent-four-post-evidence.json)：同一L上梁指定垂厚1.0699996948mm、原側面橫寬1.711939–1.711968mm；預先按實際L_post02支承重心選目標，四首根5.800117／6.138205／6.466072／9.390374mm，抵柱距4.510003／4.772890／5.027830／7.301683mm均在首次出口前，z±0.01mm仍先抵柱，柱點下射到z0。柱頂實重疊2.243951mm²、柱腳partial1.096856mm²。梁塔局部footprint僅1.103046mm²且0.4mm侵蝕為空，不能拿整塔51.2mm²冒充梁局部頸寬；其他實柱支承需保留。上述皆指定位置的模型毫米，不是建物實測。
- [可攜證據索引](qa-dense/portable-evidence-index.json)新增嚴格JSON副本，null air明確為無第三入射，raw gz與9份根JSON位元不變。原兩旗標、原共面長值不洗綠。
- 原始STL／重建／saved Blend一致，5PNG逐bytes重渲一致，正背同列及metadata核過。仍應試切片、規劃棚梁／外簷支撐及小心拆支撐；不可任意縮小。未知背窗、PV省略、坡地與高度有界推估、跨年來源限制全部保留。


## 2026-11-13 入口階梯代理補色
本次實取並實看校方原內院全景：https://eng.ypu.edu.tw/var/file/56/1056/img/2093/511170839.jpg 。v2 當時 HTTP503 的記錄仍屬原歷史，本次已成功取得不回改舊紀錄。拍攝日期未知，非2026現況或精準測色。
僅原 compact 入口階梯五踏面及五立面共十個完整連通共面域、22面，由明示未知0指定新增近似灰色材5（#969B98，roughness0.88）；原五材值、其餘5006面指標、2488頂點/5028面及所有transform不變。來源可辨玻璃入口短灰階；模型門位、五級數量/尺度與後兩級原布林截短仍粗代理，不稱測繪或等同廣場大階。照片光影不作材質成分認定；階梯側壁、人工前院/基座/坡地、屋頂、既有v2推估均不動，不切新界。
七張原生900×800視圖和原相機/照明保持；原scene/STL/previews/首頁代表圖與歷史工程QA不動。原配準/尺度/厚度及有限例外仍有效，未實體試印，補色不是全面列印認證。SOURCE-QA為送審快照，最終判定見獨審與交付記錄。
