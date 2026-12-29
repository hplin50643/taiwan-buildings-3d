# 國立臺北教育大學｜大禮堂

臺北校區。自行以公開照片和平面資料建立的外觀近似模型；不是下載第三方3D模型、測繪成果或建築施工圖。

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

[<img src="../../../../../docs/display/table-thumbnails/8bdd1d44483eea27786a3a73.webp" alt="正斜視" width="240">](appearance/front.webp)<br>正斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/122d6862112ce05f7937c88e.webp" alt="來源角度" width="240">](appearance/source-angle.webp)<br>來源角度

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a365df2cf33e84f76943c221.webp" alt="立面" width="240">](appearance/elevation.webp)<br>立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/eb338354d19cf1aa9f86cb3e.webp" alt="背向" width="240">](appearance/rear.webp)<br>背向

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/82f7293d239ea427be773078.webp" alt="上視" width="240">](appearance/top.webp)<br>上視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4f92bd581012f97fae49ae6e.webp" alt="左側" width="240">](appearance/left.webp)<br>左側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/8ea0eef210d2a7f67ea00df3.webp" alt="右側" width="240">](appearance/right.webp)<br>右側

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點圖可看全尺寸無失真 WebP。七張均以現行彩色模型重繪核對。舊工程圖與比較圖仍供查核，不列入目前展示。

[彩色 3MF](appearance.3mf) · [彩色 Blender](appearance.blend) · [現行展示校驗](CHECKSUM-SCOPE.md) · [SHA-256](SHA256SUMS)

## 外觀範圍

本包延續既有完整外觀近似，不是測繪／BIM或2026現況認證。原4695頂點、9474三角面、150×66×37.3mm、transform、STL、scene、8 張原工程預覽保留。原交付無OBJ。

### 舊版側背續色

保留原前長拱廊磚紅、灰石拱圈／柱腳／簷線與前坡灰瓦色。較早的側背續色依據審閱過的拱廊及兩端入口照片、原構件界線和同棟材料家族，續色1,146個原中性面：後外牆、後坡、後簷、兩端既有石帶及側背凹窗背面。全數原彩面、幾何與材料值保留，不增加窗、紋理或飾物。側山牆／扶壁與前廊內壁的實際灰石／淺牆／磚色混材沒有原模型界線，整面保留中性，避免任意斜色塊；後整牆採同棟主材延續推估，開口回折仍未確證。不是全四面實景復原或2026現況確認。

[來源與材料限制](APPEARANCE.md)。原STL／scene、原預覽與列印QA保留；該次未重測原列印篩檢、不宣稱實體試印。

### 現行模型的低坡壓頂續色

兩端低坡山牆頂窄條各一完整連通共面域，共4面[7797,7799,8613,8614]，由明示未知0改為既有石材家族2。原山牆到x±70.35、屋面止於±70，露出0.35mm斜頂窄條；原角扶壁與中扶壁隔開低段。只處理y−19.85..−6.15、z20.857..31.072的兩完整域，不新增厚度、不切界。其餘9470面及原5材值不改。

[來源公開頁](https://juliepr168.blogspot.com/2024/09/blog-post_11.html)的兩端斜照可辨入口上方灰壓頂與紅磚、深瓦有別；頁面2024-09-12為發表日，非確定攝影日。頂面並非每點直接可見，採同構件材質家族近似，未校準色值。上段峰頂不處理；廣端牆灰基腳／紅磚及廊內混材仍留未知，非實物必然灰。原幾何對應為目測代理，不能稱已精測壓頂。

現行圖維持 900×800、Cycles CPU 96 samples、seed 0、單執行緒及不降噪的原鏡頭與照明。見 [壓頂來源審核](COPING-SOURCE-QA.json)、[數值檢查](COPING-NUMERIC-QA.json)與[獨立審核](COPING-INDEPENDENT-QA.json)。

## 範圍與來源時點

整體外觀近似；拱廊朝向、14拱與兩端山牆按照片核對。

保留七組雙拱、可進深的通長拱廊、非對稱屋坡、背面連續高拱凹窗及山牆扶壁。背面細窗格省略，以免厚化後誤讀成多排方窗。兩端有中央高拱與矩形側翼窗；B端另建斜坡平台，D端未套用。B/D端細部遮蔽與比例為近似，未宣稱完全對稱測繪。未重現屋瓦、磚縫、玻璃、小五金；山牆尺寸、高度與隱蔽局部為目視近似。

官方防災計畫為2023年10月25日版本，實拍攝影日期未載。來源頁更新日不視為攝影日期。大禮堂原建模記錄另列EXIF標示2026年8月22日的四面照片；既有側背續色報告未重讀該四張像素／EXIF，不視作新的修正證據，也不能由此保證2026現況。該次另讀2024年9月12日發表旅記的兩端入口、拱廊與前坡照片，發表日不是攝影日；數位島嶼近照的拍攝標示與EXIF展示日期互有差異，照實記錄。

原照片、原PDF及照片對照只用於私人QA，不隨公開包散布。來源精確URL與支持特徵見 [sources.json](sources.json)。

## 模型檔案

- [model.stl](model.stl)：實際交付網格，毫米單位，含底座最長150毫米
- [scene.blend](scene.blend)：由相同STL匯入的可編修網格，參數建模來源為 [build_model.py](build_model.py)
- [requirements.txt](requirements.txt)：Python依賴；執行 python build_model.py 可重建
- [render_preview.py](render_preview.py)：用 Blender 實際讀取交付STL渲染，非示意效果圖

## 列印與驗證

底座朝下。每館獨立縮放，不能直接拼為同一比例校園。建議先在自己的切片器檢查；拱頂、雨遮、百葉與屋簷的懸伸可能需要支撐。長圓窗框、拱邊與窗格屬細件，拆支撐時容易損傷。沒有實體試印，亦未聲稱Cura或Prusa的實際工具路徑驗證、不用支撐或保證可印。

[validation.json](validation.json) 檢查原始STL水密、原法向與繞序、正體積、每邊兩面、vertex link單環、單一連通表面、無分離內殼、尺寸、獨立重建SHA及Blend幾何一致。

[contour-validity-check.json](contour-validity-check.json) 逐0.2毫米、固定z偏移0.071毫米檢查閉合與每個/合成Polygon有效性；不允許repair後算通過。[thin-feature-check.json](thin-feature-check.json) 是canonical fail-closed v3的0.8毫米參考opening輔助篩檢，採1毫米抽樣，不等於全面最小壁厚或切片工具路徑。

驗證命令：python validate_model.py；python check_contour_validity.py；python check_thin_features.py。需先以 blender -b -t 2 -P render_preview.py 建立scene.blend。

## 歷史與工程限制
原七組雙拱、通長拱廊、非對稱屋坡、兩端差異、後高拱凹窗與B端平台仍是既有近似。原有後牆/後瓦坡與後窗同族推估不升級為實測。原validation.json、contour-validity-check.json、thin-feature-check.json等歷史工程資料保留，不是本輪重測或完整製造認證。未實體試印，未Cura/Prusa實際切片；不保證AMS、任意多色切片器、免支撐或任意縮放可印。拱頂、簷口、凹窗及薄部風險仍在。

舊版本仍在原Git歷史中；本次公開QA只綁公開產物。私人研究與比較不隨包分發。

## 歷史外觀核對

[舊版同相機正斜視](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-assembly-hall/appearance-review-v2/original-front.png) · [舊版同相機背向](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-assembly-hall/appearance-review-v2/original-rear.png)。

[逐點逐面／材料驗證](appearance-review-v2/model-verification.json) · [完整原面界線](appearance-review-v2/boundary-continuity-audit.json) · [來源判讀](appearance-review-v2/source-register.json) · [九張真渲染審閱](appearance-review-v2/color-continuity-review.json) · [乾淨重建](appearance-review-v2/clean-rebuild-equality.json)。

原外觀與工程核對的作用域見 [CHECKSUM-SCOPE.md](CHECKSUM-SCOPE.md)。
