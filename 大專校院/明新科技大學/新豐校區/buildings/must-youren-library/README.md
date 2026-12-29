# 明新科技大學右任紀念圖書館｜150mm 有界近似

## 模型預覽

### 2026-11-18 限定補色版

外側 4 條淺拱實帶的 260 個原三角，淺黃代理。本次不增加套數、不改原始 STL 幾何，未補部位不代表實景材色。未實體試印。

[彩色 3MF](model-colored.3mf) · [可編輯 Blend](scene.blend) · [原 STL](model.stl) · [本版 3MF 相容性查核](3MF-COMPATIBILITY-QA.json) · [原建模與場景查核（歷史）](independent-verification.json) · [公開版清單](COLOR-RELEASE-MANIFEST.json) · [SHA256SUMS](SHA256SUMS)

<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

現版模型預覽

</th>
<th width="33.33%" align="center">

現版模型預覽

</th>
<th width="33.33%" align="center">

現版模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fe140d6fa4ba75efd851b085.webp" alt="前斜視／正面" width="240">](<previews/color-20261118/front.webp>)<br>前斜視／正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/dca4eabbddc796094cbdb947.webp" alt="後斜視" width="240">](<previews/rear.webp>)<br>後斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/33307220142f9fb3d0f5d24c.webp" alt="立面" width="240">](<previews/elevation.webp>)<br>立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7c4e5eb3539f9db6e47923e7.webp" alt="頂視" width="240">](<previews/top.webp>)<br>頂視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4d81dd3c83fb9a1fe41d6731.webp" alt="左側" width="240">](<previews/left.webp>)<br>左側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b95a9fc4d8cc81095d037569.webp" alt="右側" width="240">](<previews/right.webp>)<br>右側

</td>
</tr>
</tbody>
</table>

3MF 交付版僅補一個物件預設材質索引，嚴格 SDK 可讀取並在私有副本改色存回重開；原逐面色值、網格、Blender 與預覽不變。[公開相容化程式](source/normalize_3mf_compat.py)可重做此格式步驟。舊查核僅為建模檔案歷史，本版嚴格互通以新版相容性查核為準。

上級索引原代表圖保持原檔；新版彩色渲染請以上表為準。新色適用範圍及試印限制如下。下方舊版本導覽及資料只為歷史保存，舊面數、舊預覽與舊驗證不代表現版；以本章下載與公開版清單為準。

從固定GitHub基底 `8f90ae2478f00cce6832a07de537f7d333f6dbc0` 重新下載、查證及製作，不是中斷前完成包的位元恢復。館名為右任紀念圖書館，非友仁。

## 僅外四帶
只補既有17拱序列中i1、3、13、15四條外側不透明拱內完整平面，各65三角面，共260面／1001.221771 mm²，0→新材質3 `#DDD2A5`。中央i5、7、9、11四條因原雨棚後切與同平面缺口混域保持HOLD，不任意挑三角拼色塊。

官方登入頁複合背景可辨淺黃實帶、白拱框與深色窗帶；白色半透明疊層、植栽及小圖遮擋部分僅由同一完整帶延續推論，不是逐點照片證實。色值是未校準代理，不是塗料量測；拍攝日不明，不保證2026現況。白框、窗、側返回面、頂底、雨棚、地面、屋頂及其他面均不擴色。私人複合圖、HTML、CSS不隨公開包散布。

## 幾何與交付
原STL位元不變，5731頂點／11530三角面。原三個顯示材質保留，未補區原色只是預覽對比，非實際材質證明。原孤立Material以fake-user保留，原相機、world等保持。原repo無OBJ，本次不新增。

`scene.blend`可編輯；`model-colored.3mf`與原STL幾何面序相同，四種表面材料不是已分割多料實體。`face-colors.json`、`domain.json`、`palette.json`記錄面域。六視圖在previews；完整新重建程式、基底及私人查證資料另存備份。原建構程式不自動產生本次顏色。

原模型製造限制見original-model-notes.md，其歷史驗收不代表本版發布批准。未重跑原薄特徵與層檢，不能因補色驗證而消除原警告；未做GUI切片、實體試印或支撐驗證。

## 新版檢核限制
獨立檢核確認原相機、world、原三材與其餘可安全讀取持久設定保留。Blender4.3.2讀取UV Sculpt懸空工具指標會崩潰，該子域排除；執行期依賴圖及session欄位也排除，不宣稱全檔位元一致。詳見independent-verification.json。

## 歷史版導覽與說明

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

正面 actual STL<br>[<img src="../../../../../docs/display/table-thumbnails/8ef8add562d52bd33b1c5433.webp" alt="正面" width="240">](<previews/front.webp>)

</td>
<td width="33.33%" align="center">

背面 actual STL<br>[<img src="../../../../../docs/display/table-thumbnails/dca4eabbddc796094cbdb947.webp" alt="背面" width="240">](<previews/rear.webp>)

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 來源與近似範圍

以2018正射屋頂、2022校方正面及官方1–4F導覽圖製作現館地上外觀。4F+B1及館內上層挑空不代表屋頂開天井；本件採閉合實心外觀，不建地下室、室內或隱藏封閉內腔。1985／1986現館歷史口徑未閉環，不宣稱確定竣工日。

保留17高拱帶（9深凹暗窗、8平實淺帶）、背接窗格、短柱雨簷、真凹入口、圓角外屋面及四坡採光頂。8實帶無窗格，原面射線分別驗深退0.93m／淺退0.08m名義值。背面與側面窗飾缺直接實證，素面僅保守省略，不表示實建無窗，也不是四立面精確復原。背／側預覽直接附此簡化標示。

主體名義44×44m、圓角R4.1m。2018同圖圓角直邊延長虛角四邊約45.0／41.4／44.8／42.1m，工作界42–46m；白立面、屋面內緣口徑及高程視差未閉環，屋頂投影不等於牆基。四坡底框21.7–22.1m，採名義22m（20.5–23m界），同圖比約0.49／0.52，模型0.50。不是精確44m測繪。最高23.5m（工作寬界20–27m）、坡頂升高2.8m均照片推估，非官方測量。

NW後長帶21×5m、NE側短塊13.4×2.7m依同圖端點量級放置在相鄰近垂直兩邊；不是兩條平行對置。長帶可能含較低屋面，僅做0.5m名義高差，短塊0.95m、SW設備箱1.15m高差均推估。近入口階坪簡化，不包含完整坡地與植栽。[完整來源及描點](sources.json)。來源原圖私人留存，不隨包重散布。

## 列印與數位QA

150 × 150 × 66.45mm，底板3mm，名義比例約1:370.4，底座朝下。原STL單水密連通表面、每邊兩面、頂點link單環、正體積；不以repair修原網格。原創CSG來源的簡化公差0.00003mm僅在輸出前建模使用。重建STL SHA、Blend幾何與九張actual PNG須一致，正式結果見[QA](qa-summary.json)。

0.2mm層距、0.071mm起點共332層、722個原Polygon，逐件侵蝕及opening皆零消失、零分裂。仍有1整層、331跨層構件樣本損失>1%（兩根雨簷柱112樣本、正面拱頂／邊框218樣本、採光頂截平尖頂1樣本），不能自動當成全部薄件合格；已獨立重現並核可下列特定例外。

最差z=58.271mm，原面積1.7944630760mm²，損失0.1381522415mm²（7.69880659%），保留92.30119341%，此一矩形截面的0.41mm頂點鄰域外損失為0。全部高損樣本仍有角外非零，最大於z=58.671mm，0.000511942012mm²（該原截面0.00538397%），不能概稱純四角。

全部331高損樣本的原STL局部法向兩向caliper最小1.006995422mm；指定窗框／門格局部原面caliper最小0.809999466mm。34拱邊、暗窗直框27點／橫框33點、入口7直框共101背接射線、兩短柱下接底上接簷、3屋突與採光頂向下根接皆保留證據。局部射線不是全方向全域最小壁厚或強度證明。數值可隨浮點／幾何庫微變，非零值不得抹除。未試印，不可任意縮小；雨簷、拱頂與細框須實際切片判斷支撐。

## 重現與檔案

依requirements.txt安裝環境及Blender 4.3.2，執行`python build_model.py`、`blender -b -t 4 -P render_preview.py`。舊版全套 QA 的輸入條件見下方。預覽文字只標示來源限制，不改STL幾何。

- [STL](model.stl)、[Blend](scene.blend)、[原創參數](build_model.py)
- [原網格／重建／PNG驗證](validation.json)、[逐層](layer-opening-check.json)、[逐原Polygon](detailed-component-check.json)
- [非零薄損審查](thin-feature-review.json)、[局部caliper](warning-caliper-check.json)、[根證據](root-ray-check.json)、[17交替帶與凹深](open-space-check.json)
- [九視圖manifest](render-manifest.json)、[完整SHA256](SHA256SUMS)

狀態：作者數位QA及外觀核准後凍結，已完成獨立審核與下列特定薄損例外判定；不宣稱實體試印通過。

## 獨立原面補充
332層722原Polygon零侵蝕／opening分裂或消失。331跨層警告仍分112柱樣本、218拱冠／邊段及1截尖頂；最大構件損失7.69880658786%、保留92.30119341214%，唯一>1%整層損失1.17005322693%。非凸拱段保留原始截面與開運算，不用矩形mask替代。
作者高損樣本XY兩向caliper最小1.006995422mm，不等於斜曲面真法線厚度。獨立17拱各30位置共510筆原三角面法線量測最小0.9177203mm，34處下端背接主牆重現，未見封閉薄皮。門格0.809999466mm是另項背接浮雕的局部值；兩門柱法線2.2679996mm與採光頂主體根亦另驗，不能混為全域最小壁厚。
原頂點0.41mm區外損失最高0.000511942012mm²；只為辨識真轉角而去除0.00001mm內共線細分點後，同樣0.41mm區外最高0.001187490485mm²／原構件0.03011838706%，保留兩種口徑，不能概稱純角零損。這是指定有限薄細節與根證據的特例，非全方向壁厚、強度或印製保證；細拱、窗框、門格和懸挑需實際切片、支撐與拆除評估，不得任意縮小，未實體試印。

> 現行預覽請依 [WebP 校驗](../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%98%8E%E6%96%B0%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%96%B0%E8%B1%90%E6%A0%A1%E5%8D%80/buildings/must-youren-library/README.md)。

## 現行 WebP 校驗與歷史 QA

請在儲存庫根目錄核對本套件的現行 WebP。

```sh
python3 tools/verify_webp_publication.py --package '大專校院/明新科技大學/新豐校區/buildings/must-youren-library'
```

舊版 `run_all_checks.py` 逐檔核對原始 PNG。可讀的固定版本 `a869584a` 中，`previews/rear.png` 與 `previews/top.png` 的 SHA-256 已和原 `render-manifest.json` 的紀錄不符。這項差異在遷移前的 `cd2d74ae` 已存在，目前未核實可完整重跑的原始封存。

如取得含完整套件且原 PNG 與清單一致的封存，請以可信的封存 SHA-256 設定 `QA_ARCHIVE_SHA256`，並以封存路徑設定 `QA_ARCHIVE`，再從儲存庫根目錄執行原命令。

```sh
python3 tools/run_historical_qa.py '大專校院/明新科技大學/新豐校區/buildings/must-youren-library' --archive "$QA_ARCHIVE" --archive-sha256 "$QA_ARCHIVE_SHA256" -- python run_all_checks.py
```
