# 行政大樓與北側廊亭（2006–2020參考版）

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

[<img src="../../../../../docs/display/table-thumbnails/c12fa23e8e7fa12c739de7c5.webp" alt="主要入口" width="240">](previews/front.webp)<br>主要入口

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/5dee240a9e0e98a4d960b575.webp" alt="北側院落與灰色廊亭屋頂" width="240">](previews/rear.webp)<br>北側院落與灰色廊亭屋頂

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/20708bdf45cc1b04848d6130.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視

</td>
</tr>
</tbody>
</table>

國立東華大學壽豐校區。依公開照片及官方平面，自行編寫參數式外觀近似模型，未擷取現成3D mesh。全校及全國仍未完成。

參考年代：2006–2020完成外觀實拍；2026演練所附平面僅用於棟界和翼配置。不是2026年震後現況測繪。

## 模型與下載


- [STL列印模型](model.stl)
- [可編輯Blender場景](scene.blend)：匯入實際交付STL的網格，預覽顏色不隨STL保存
- [參數化重建腳本](build_model.py)與[相依版本](requirements.txt)
- [來源與採用範圍](sources.json)
- [模型資訊](model-info.json)

含底座150.0 × 148.0 × 70.9 mm，最長150mm；單位毫米、每件獨立比例。前視為主要入口方向，後視看院落與後翼。座標跟隨官方平面表達方向，未作精確地理定向或工程測量。

## 保留與簡化

- 高南翼、兩條不等長側翼圍成北向開放院落
- 南面寬曲弧門廳與北院半圓玻璃門廳；後者有上部圓鼓量體
- 分段雙坡山牆屋頂、主翼長形採光窗帶與水平樓層線
- 東北側高塔的分段退縮、粗化直立凹槽、開放頂冠與階梯式頂蓋
- 北側真正開放柱廊及八角亭，柱與頂板合為可檢驗的單一實體
- 西側端部低層露臺量體及入口階梯

所有比例為照片估算，樓高、進深、窗數、山牆坡度、兩側翼長度與塔冠細節均非施工尺寸。玻璃用凹面表現，線腳及塔冠支柱刻意加粗；細欄杆、天線、玻璃細框與景觀省略。遮蔽的西側端部與接縫保守簡化，沒有建內部辦公室。

## 年代與震後狀態

行政大樓2026災後工程表列結構補強與第一期裝修完成、第二期仍準備招標；另有消防及室內整修作業。2026-09演練所附逃生圖只核三翼／塔樓與廊亭棟界，不是2026外觀照片，亦不表示所有修繕結束。本模型不加入未有清楚實拍支持的震後外部構造，不聲稱舊照等於2026現況。

## 重建與數位QA

Python 3.12、Blender 4.3.2以上；安裝requirements.txt後：

```sh
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python check_contour_validity.py
python check_thin_features.py
```

上方重建在暫存副本執行，產生的 PNG 是中間檔。對已發布模型安裝 Pillow 後執行 `sha256sum -c SHA256SUMS` 和 `python verify_package.py`；可加跑 `python verify_display.py --replay /path/to/temporary-model` 對照今日 WebP 與重繪像素。原 [包裝驗證報告](package-validation.json) 是留存的歷史檔，驗證程式不覆寫它。

- [原STL、獨立重建與Blend檢查](validation.json)：原始法向及繞序、正體積、水密、每邊兩面、vertex link單一環、單一連通表面殼與無封閉內腔殼、150mm上限；獨立暫存來源重建SHA一致，saved Blend與STL幾何一致
- [0.2mm逐層輪廓](contour-validity-check.json)：z起點0.071mm，共355層，節點degree2閉合，各Polygon及組合Polygon有效
- [薄特徵篩檢](thin-feature-check.json)：canonical v3 shared-edge交點，1mm層距、0.8mm參考寬度opening，共71層；最大面積損失0.863%
- [canonical v3原檔](thin_canonical_v3.py)保持已核SHA256 059f7378c74a1400dcf010365ebf35df3027fd853f1c960462a233dc68ce8915；[wrapper](check_thin_features.py)增加報告防沿用、STL SHA綁定及1%門檻，沒有改演算法
- [包裝驗證](package-validation.json)及[逐檔SHA256](SHA256SUMS)

invalid輪廓直接assert非零退出，不以buffer(0)、make_valid或修復過的STL掩蓋。形態opening只作薄特徵輔助篩檢，不是全面壁厚或支撐分析。

## 列印提醒

STL以毫米匯入，底座朝下，先以0.2mm層高檢查。北側長廊、八角亭、深入口、屋簷與高塔頂冠的開孔／頂蓋可能需要支撐。塔冠支柱已厚化約4mm，仍須確認橋接與支撐可移除；不要再任意縮小。

未實體試印，也未執行Cura／PrusaSlicer工具路徑驗證；數位QA不能保證可印或免支撐。

## 版本

2026-10-13外觀覆核通過，完整包凍結供獨立幾何審核。公開包只含來源URL與說明，不重新散布原照片或PDF。

[返回壽豐校區](../../README.md) · [返回學校圖鑑](../../../README.md)

北側八角亭與連廊屋頂依 [校史 2006-12-06 北側實拍](https://rb001.ndhu.edu.tw/var/file/1/1001/pictures/573/part_182168_7772168_08618.jpg)以偏淺灰作近似展示。只修改 [指定屋頂的材質](display/material-proof.json)，不是精確色票、材料鑑定或震後現況；塔樓、三翼、柱體與印製 STL 均不變。

[現行 WebP 及原始 PNG 的固定版本證明](display/preview-proof.json)。原正背合圖改成同表兩張可放大的視圖，原始標註改放在圖說，不再疊加在圖片裡。
