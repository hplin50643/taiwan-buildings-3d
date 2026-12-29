# 成大修齊大樓｜入口整前框撤色勘誤

本次不是新增磚色，也不是全館補色。將入口y=-32整個共面連通域18面撤為未知中性（原16灰框+2階灰標籤）。原材數[479,611,54,4,144,753,59]改為[479,595,54,4,142,771,59]。外觀已配色不含展示底座59面，由1292降至1274；中性753增至771。總2104三角不變，七palette名稱/索引/HEX精確保持。

舊官方FLLD正照700×525與校方素材139之445×594原像素重新實看，入口柱腹有大幅紅磚與灰窄飾，不能支持原整前框一律灰。照片同時清楚支持上下灰橫框，本次並非否認其灰色；但原共面域沒有可沿實景材界隔離的拓撲，故撤整域保守犧牲已知灰橫框，避免任選三角、造新材界或整框染磚。原2個階灰標籤面同在此域，也一併撤回，不更動真階梯其他面。

範圍僅x[-23.5,7.5],y=-32,z10..27完整18面；舊33混材共面域減為32，其他32域逐面和材索引保持，不能聲稱整體零混域。其他原配色不變亦不由本次重新背書。主塔弧面/粗灰帶、左單大拱不對街多拱、右高端不可辨、屋與後側未核等限制保留。

46原件逐Git blob核，STL/build/原工程檔保留；[歷史繁中說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/accf5fd2215168ab1138a2a8bd1b83d2c3e1668d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%85%89%E5%BE%A9%E6%A0%A1%E5%8D%80/buildings/hsiu-chi-building/README.zh-TW.md)已固定在原提交，沒有原OBJ。來源是舊官方照片再審，刊登/上傳年不等拍攝，素材3631帶鷹架只作補充可見背景，不宣稱2025竣工或2026現況。不改幾何、不實測、不試印、不重認證工程或多料切片。照片私人保存，不公開或貼圖。

PORTAL-WITHDRAWAL來源QA是固定pending快照，最終獨審另檔。以下原配色數與來源敘述為歷史。

<a name="現版模型預覽"></a>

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

[<img src="display/preview-640.webp" alt="斜視" width="240">](display/preview.webp)<br>斜視

</td>
<td width="33.33%" align="center">

[<img src="display/rear-640.webp" alt="背斜" width="240">](display/rear.webp)<br>背斜

</td>
<td width="33.33%" align="center">

[<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)<br>正面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/back-640.webp" alt="背面" width="240">](display/back.webp)<br>背面

</td>
<td width="33.33%" align="center">

[<img src="display/west-640.webp" alt="左側" width="240">](display/west.webp)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="display/east-640.webp" alt="右側" width="240">](display/east.webp)<br>右側

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/top-640.webp" alt="頂面" width="240">](display/top.webp)<br>頂面

</td>
<td width="33.33%" align="center">

[<img src="display/entry-detail-640.webp" alt="入口" width="240">](entry-detail.webp)<br>入口

</td>
<td width="33.33%" align="center">

[<img src="display/facade-detail-640.webp" alt="立面" width="240">](facade-detail.webp)<br>立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="display/roof-detail-640.webp" alt="屋面" width="240">](roof-detail.webp)<br>屋面

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 原版說明與限制

本次只更新原有模型的材質與渲染，**原 2104 三角形／STL 不變，同項目更新、不增加套數**。有證主入口與右翼採紅磚／灰框色族；左大拱、最右高端塊、後側與未見面保持中性。不是新測繪或 2026 現況色彩復原。

## 材色範圍與限制

- 官方成大素材網與外文系正面照片支持主塔磚紅、灰色頂層／橫帶、入口灰框、右翼紅磚與深灰斜屋面。色碼是低飽和展示近似，非儀器色票或修復色號。
- 最右高端塊未能與官方正照唯一對位，整個前皮與窗凹都保中性；只中段右翼採有證磚色。原模型弧塔半徑、樓帶與開口仍是舊版粗化；本次照片**不重新證明這些幾何準確**。街側多拱實景不能直接套到模型左邊單一大拱，該區保中性。
- 既有三角面沒有全部真實塗裝邊界；不切面、不增構件。入口外框採整面灰，未精確重現紅磚柱腹；右翼窗帶與主塔橫帶亦沿既有面粗化，不代表每一塊灰面都是實景灰漆。
- 凹底深灰只顯示陰影，不宣稱所有洞口是玻璃。照片原有字樣、磚縫、欄杆與石碑不新增。
- 平屋頂、背側、未證端牆等中性不是現地色彩。正面有證斜屋面深灰，未知屋背不推定。
- 照片上傳年份不是拍攝年份；官方資料含不同時期外觀與整修訊息，不拼稱某一年精確竣工色。

## 檔案與重現

彩色外觀：[appearance.3mf](appearance.3mf)、[scene.blend](scene.blend)。STL 本身不含顏色；原 [model.stl](model.stl) 與 [build_model.py](build_model.py) 字節保留。原包沒有 OBJ，不宣稱保留不存在的原 OBJ。

依原 requirements 安裝後：

```sh
python colorize_model.py
python export_appearance.py
python validate_color.py
blender -b -t 2 -P render_color.py
blender -b --python-exit-code 1 -P verify_color_scene.py
```

保留的 `previews/`、`render_preview.py`、原 `validation.json` 等為**舊單色版本歷程**，不是本次彩色結果或新材色 QA。新檔由 `COLOR-FORMAT-GEOMETRY-QA.json`、`SCENE-QA.json`、`DELIVERY-QA.json` 與獨立視覺審核綁定。隔離重建目錄保留，不自動刪檔。

## 列印限制

七材質外觀 3MF 不是已驗證的四色耗材切片專案。未實際列印、未切片驗證；原支撐、薄件及近似幾何限制繼續適用，材色不改善原幾何精度。尺寸約 150 × 83 × 55.9 mm，獨立縮尺，不作工程依據。

## 色彩來源與權利

- [成大素材網入口實景](https://material.ncku.edu.tw/picture.php?/139)
- [成大素材網街側對照](https://material.ncku.edu.tw/picture.php?/3587)
- [外文系沿革正面實景](https://flld.ncku.edu.tw/p/412-1165-31511.php?Lang=zh-tw)

成大素材網標示非商業使用及署名要求，來源 credit：**成大素材網**；系所照片未確認 CC 授權。照片、原頁、裁圖只作私人參考，不隨模型公開、不作紋理。模型套件的授權不涵蓋照片權利，也不保證商用。完整來源角色與限制見 `COLOR-SOURCE-REGISTER.json`。

原幾何為成大光復校區修齊大樓（文學院暨語言中心），校方 GIS A022／R1A-47-0；舊 scene 模板物件名稱錯留 student-activity-center 已在新色版更正，但這不是另一棟建築或新增套數。

[展示圖與校驗](display/README.md)。點選縮圖可查看同視角原尺寸。
