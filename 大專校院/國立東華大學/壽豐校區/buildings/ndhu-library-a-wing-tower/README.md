# 圖資大樓A棟與塔樓（2000–2020歷史外觀參考）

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

[<img src="../../../../../docs/display/table-thumbnails/a46cf5b5492d439881106493.webp" alt="南側與前庭" width="240">](previews/front.webp)<br>南側與前庭

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/75a189275de469da5b162630.webp" alt="北側與平頂退階（不含 B 棟）" width="240">](previews/rear.webp)<br>北側與平頂退階（不含 B 棟）

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/35eab298468068c49fe9cb86.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ce61ea87b6057efd8bb67ff0.webp" alt="南側正立面" width="240">](previews/front-elevation.webp)<br>南側正立面

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

國立東華大學壽豐校區圖書館。依官方A1–6F平面及多角度實拍自建的參數化外觀近似，完整排除B棟資訊中心長條量體。沒有擷取現成3D mesh；全校及全國仍未完成。

## 建物沿革

由王博仲建築師設計，1998 年 5 月 12 日動土，2001 年 9 月 18 日正式啟用。啟用初期圖書館使用一至三樓，2006 年增用四樓，2011 年美崙校區館藏併入後，六層樓皆作為圖書館使用。見[東華大學校史：圖資大樓](https://rb001.ndhu.edu.tw/p/405-1001-182169,c19339.php)與[東華大學圖書館簡史](https://lib.ndhu.edu.tw/p/412-1175-20794.php?Lang=zh-tw)。

## 模型的照片年代

南正面以 2020 年 1 月 7 日的完成後照片為主，並與 2001 年的南面照片交叉比對；屋頂及北面主要依 2000 年施工期影像。屋頂平面另比對 2026 年公告附圖的空照底圖，該底圖沒有標示拍攝日期。以上是建模參考年代，不是同一年的竣工紀錄，也不代表 2026 年震後現況。

## 模型與附件

- [STL模型](model.stl)，[可編輯Blender場景](scene.blend)
- [參數化重建腳本](build_model.py)，[相依版本](requirements.txt)
- [來源及各自支持範圍](sources.json)，[生成前逐立面觀察](facade-observations.md)
- [模型資訊](model-info.json)


含底座150 × 108 × 70.132 mm，最長150mm，每館獨立比例；單位毫米。座標+y為校園北、-y為行政大樓／南入口方向，校園軸與真北約有20度差異，未作測量級地理定位。scene.blend由實際STL匯入，為可編修網格；build_model.py是參數化重建來源，預覽色彩不隨STL保存。

## 保留與簡化

- A棟H形四層側翼與中央較高六層橫體；低翼屬A，不能因5F平面未畫低翼而排除
- 中央高體周邊坡頂包圍內凹平屋面，南雙低翼的坡頂向北沿高體兩側延伸；北短翼是平頂退階，沒有鏡像南面坡屋頂
- 南面中央三大玻璃跨、上下兩段高玻璃帶、較細的柱間豎槽及最上緣左右小窗群
- 南低翼中央直立玻璃帶、兩側三個窄窗的分組、頂層三組寬橫窗；玻璃以有背板凹面與加粗橫框表示
- 南偏西的狹長塔樓、豎向槽、突出腰帶、雙段觀景冠及開放頂冠
- 南入口前庭、弧形階梯與兩側開放柱廊；中央不填為實心高盒，亦沒有橫梁橫跨整個入口
- 北面三大玻璃跨及階梯狀平頂低翼；B棟的三層圓弧玻璃長條完全排除

進深、樓高、屋頂坡度、窗數、接縫均為照片和平面估算，不是施工尺寸。北面只有施工期照片，2001年後該面細部是否變動未能核實；側面遮蔽窗與服務構造保守簡化。未建內部藏書、樓板、房間、細欄杆、玻璃細框、空調與天線。各凹槽、薄簷、塔冠柱因微縮加粗；頂冠柱截面約4 × 4mm。

## 2026工程狀態

官方行政會議紀錄列2026年1/23–2/26塔樓BRB安裝及防水漆。S05「行政大樓及圖書館結構修復補強工程」官方進度頁截至本次查閱列7/21竣工確認、9/18驗收合格，所以不能概括為該補強仍施工。另一項圖書館4–6F裝修依2026-08-24公告，自2026-08-27施工、預計2027-02-25完工。S05完成不等於所有裝修或外觀恢復完成；本模型不添加未有清楚實拍支持的震後構造。

## 重建及fail-closed數位QA

Python 3.12與Blender 4.3.2以上，安裝requirements.txt後：

```sh
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python check_contour_validity.py
python check_thin_features.py
```

上方重建在暫存副本執行，產生的 PNG 是中間檔。對已發布模型安裝 Pillow 後執行 `sha256sum -c SHA256SUMS` 和 `python verify_package.py`；可加跑 `python verify_display.py --replay /path/to/temporary-model` 對照今日 WebP 與重繪像素。原 [包裝驗證報告](package-validation.json) 是留存的歷史檔，驗證程式不覆寫它。

- [原STL／獨立重建／Blend驗證](validation.json)：原法向、繞序、正體積、水密、每邊兩面、vertex link單一環、單一連通表面、無分離內腔殼、尺寸150mm，獨立重建SHA與saved Blend幾何一致
- [0.2mm逐層輪廓](contour-validity-check.json)：z起點0.071mm，節點degree2、逐環及合成Polygon valid，遇invalid直接assert非零退出
- [薄特徵篩檢](thin-feature-check.json)：1mm取樣、0.8mm參考寬度opening，最大面積損失門檻1%；屬輔助篩檢，非全面最小壁厚
- [canonical v3原檔](thin_canonical_v3.py)保持已核SHA256 059f7378c74a1400dcf010365ebf35df3027fd853f1c960462a233dc68ce8915；[wrapper](check_thin_features.py)綁定原STL SHA、阻止舊報告沿用並執行1%門檻，未改原演算法
- [原包裝驗證歷史報告](package-validation.json)，[現行逐檔 SHA256](SHA256SUMS)

不使用buffer(0)、make_valid或其他repair來掩蓋原始輪廓錯誤。

## 列印提醒及版本

STL以毫米匯入，底座朝下。屋簷、凹入口、柱廊與高塔開放頂冠的跨空頂蓋可能需要支撐；塔與屋簷易受側向碰撞，不宜任意縮小。先檢查橋接距離、支撐可移除性與實際切片結果。

未做實體試印、Cura或PrusaSlicer工具路徑，數位檢查不保證可印或免支撐。

2026-10-13 外觀覆核與原交付的數位 QA 記錄保留。此頁顯示已發布的歷史外觀參考模型。公開資料只含來源URL，不重新散布第三方原照片或PDF。

[返回壽豐校區](../../README.md) · [返回學校圖鑑](../../../README.md)

[現行 WebP 及原始 PNG 的固定版本證明](display/preview-proof.json)。原正背合圖改成同表兩張可放大的視圖，原始標註改放在圖說，不再疊加在圖片裡。
