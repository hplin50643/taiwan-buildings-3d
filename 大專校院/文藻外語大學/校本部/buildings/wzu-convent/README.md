# 修院｜既有模型局部參考補色

**局部補色未完成：僅帆形前壁、獨立灰色格框及塔孔內壁局部補色；塔身紅磚帶、窗戶及未知面未完成。** `partial_color_incomplete=true`、`fully_colored_exterior=false`。同項目`wzu-convent`／`count_delta=0`，不新增套數。

## 模型預覽

以下十張為現行局部材色模型的渲染圖。點圖可開啟 1200 × 900 無失真 WebP，與已校驗的 PNG 解碼像素完全一致。 [現行校驗與歷史版本](CHECKSUM-SCOPE.md) · [檔案 SHA-256](SHA256SUMS) · [全尺寸逐張證據](display/lossless-proof.json)。

<table width="100%">
<thead>
<tr>
<th width="33.33%">

前斜視

</th>
<th width="33.33%">

後斜視

</th>
<th width="33.33%">

正面

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/catalog/1e27d0e7c1bb5cd359cb4d83-640.webp" alt="前斜視" width="240">](display/full/preview.webp)

</td>
<td width="33.33%">

[<img src="display/rear-640.webp" alt="後斜視" width="240">](display/full/rear.webp)

</td>
<td width="33.33%">

[<img src="display/front-640.webp" alt="正面" width="240">](display/full/front.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/back-640.webp" alt="背面" width="240">](display/full/back.webp)

</td>
<td width="33.33%">

[<img src="display/west-640.webp" alt="西側" width="240">](display/full/west.webp)

</td>
<td width="33.33%">

[<img src="display/east-640.webp" alt="東側" width="240">](display/full/east.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/top-640.webp" alt="頂視" width="240">](display/full/top.webp)

</td>
<td width="33.33%">

[<img src="display/entry-detail-640.webp" alt="帆前細景" width="240">](display/full/entry-detail.webp)

</td>
<td width="33.33%">

[<img src="display/facade-detail-640.webp" alt="原格框" width="240">](display/full/facade-detail.webp)

</td>
</tr>
<tr>
<td width="33.33%">

[<img src="display/roof-detail-640.webp" alt="塔孔細景" width="240">](display/full/roof-detail.webp)

</td>
<td width="33.33%"></td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

## 材色範圍

帆形低壁真正前平面y=-38之79面，作低飽和暖灰褐石材近似；七個窄窗的背板與洞返不隨牆上色。原五凸柱與三橫梁223面、四個真透孔內壁32面採灰石色族，共255面。其餘656面未知中性，**不是實景灰色證明**。

左端梁面與主樓未知側壁共面連通，該完整域全中性，不在x=-62平面截色。格框採原box實際外表面，不把同高度主牆當梁。塔孔只採切孔四周朝內的x/z面，沒有玻璃背板；整塔正／側外壁跨紅磚帶但原沒有真分面，完整中性，禁止z100切割上色。主體窗背含窗框、反射、簾而原無分界，全中性。帆頂側、後屋、鄰棟與入口未核域中性。來源範圍差不表示實際接縫。

原990三角／坐標／尺寸／STL／原build字節完全不動，沒有新窗框、logo或幾何細節。色審不追認原近似造型，不稱現況精測。

## 來源與權利

文藻[官方校園頁](https://c005.wzu.edu.tw/category/132558)照片與官方PDF實體43頁外觀照片。拍攝日未知，PDF2025-03-12版本／2023-12表格不是拍攝日。僅看建築外觀，不使用內部應變資訊。精確URL／SHA／GO2148與獨審2147-v1在`COLOR-SOURCE-REGISTER.json`。

未確認CC授權；原照/PDF私存、不隨模型公開或作貼圖。來源權利不被repo license取代，不保證商用。來源另已私人備份，不在本公開包重傳。

## 檔案與重建

[STL](model.stl) · [材色 3MF](appearance.3mf) · [Blender 場景](scene.blend)

`appearance.3mf`含3展示材標，`scene.blend`含實際面材與相機，`color-mesh.npz`保留原三角與material index。STL自身無色且原字節不變。原公開包無OBJ；原build隔離生成的OBJ只私存，不聲稱保留原OBJ。

依`requirements.txt`執行`python colorize_model.py`、`python export_appearance.py`、`python validate_color.py`；Blender執行`render_color.py`及`verify_color_scene.py`。完整原build＋color隔離重建目錄保留不自動刪。原場景及全部原件另私存；`ORIGINAL-MONOCHROME-README.md`、舊`previews/`與原QA是單色歷程，不是本次色材QA。

## QA與列印限制

原STL／三角multiset、封閉正體積、3MF索引與隔離重建見`COLOR-*QA.json`；Blender重開見`SCENE-QA.json`；10張1200×900圖與三欄展示／圖文hash見`DELIVERY-QA.json`。人工實看另交父終審。

**未實際列印。** 三展示材標不是驗證過的四色列印工程，切片、材料映射、支撐和薄細部強度另驗，不保證直接多料成功。

[原發布版 README 與當時的校驗紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/49cb250f7170d5b4705fa71c5cbefec2eda686d7/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-convent/README.md)。

[舊版繁中 README 原文（固定歷史版本）](https://github.com/hplin50643/taiwan-buildings-3d/blob/b5764ce88ce2cc24f9530908c9e2e6812d0c09b0/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-convent/README.zh-TW.md)。
