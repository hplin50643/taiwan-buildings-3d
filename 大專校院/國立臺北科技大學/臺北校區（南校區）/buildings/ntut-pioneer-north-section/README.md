# 先鋒國際研發大樓臨忠孝東路前側段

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

[<img src="../../../../../docs/display/table-thumbnails/e5bdf9296b47cf8cbb22945d.webp" alt="正面與來源支持區域" width="240">](appearance/previews/front.webp)<br>正面與來源支持區域

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/d3cab8b5fd2f7975f10f8745.webp" alt="原截段封閉面保持中性" width="240">](appearance/previews/rear.webp)<br>原截段封閉面保持中性

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](appearance/display/preview-proof.json)。

## 本次72個遮陽盒垂直側面補色（原照片覆核與同構件近似）

重新親看瑞助營造原完整 _DSC9539 與 _DSC9542 兩角照片（SHA256 與既有來源覆核相同），可見凸盒垂直側面亦呈淺金米色百葉系統，與後方粉灰直牆不同。本版只將原 72 個遮陽盒左右側的 1,296 個原中性完整三角延伸既有淺金米色；144 組側面各含8或10面。先用146/150還原原生成器座標，每面全部頂點須共面於 x=-35+10i-4.85 或 -35+10i-1.15，並在 y=-14.05..-9.4、z=36.2+12j..40.6+12j 原盒範圍內。沒有把包圍盒內其他朝向一併染色。

原側面沒有實景細百葉刻紋，僅同系統粗表面代理，不補刻紋、不認證材質產品或測色。照片無確切拍攝日期，不稱2026現況；有遮蔽位置仍屬有界同構件推估。盒頂、盒底、接牆直柱、整片主牆、頂冠、低層混合長窗和模型截斷封閉面保持原樣。全部既有彩面保留；原14,100面／7,036頂點、座標與順序不變，其餘12,804面材質不變。

現版 QA 在 `appearance/qa-continuous-walls/`，舊 QA/來源/製造限制保留；下方舊版「盒側中性」僅由本節限定側面更新。由模型根目錄執行現行重建 `python appearance/source/build_continuous_walls.py`；交換核驗 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。歷史分類器會回復舊配色。ZIP不含第三方照片，未實體試印。

## 原版歷史說明（下方統計為前版；本次只新增72個遮陽盒的1296個原側面）

[查看模型預覽](#模型預覽)。

## 4 材質外觀版（2026-10-21）

[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/ntutpioneer-appearance.3mf) · [可編輯場景](appearance/scene.blend)

僅72遮陽盒前百葉與淺槽淡金米色、64真窗凹底與原十字框灰綠暗灰；盒側頂、牆、頂冠暗孔及混合低層玻璃中性。背面是原截段封閉面，不是整棟背立面，後側橘柱未加入。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。原單色正面（歷史檔案留存，不作本頁預覽）／原單色背面（歷史檔案留存，不作本頁預覽）

國立臺北科技大學／臺北校區（南校區）

## 範圍及年代

**局部段，不是整棟大樓。** 模型包含面向忠孝東路的北立面全高、入口門廊、兩側短回折及西側近端懸挑箱。平整背面是為列印封閉而設的截段界面，不是南向實際外牆。屋頂平面亦只封閉截段，不代表完整屋頂。

依營造商的竣工後兩角外觀實拍自建；照片未標攝影日期，不能當作2026現場記錄。官方資料分別記載2020年8月竣工、2021年5月驗收及改名、2022開幕使用。原工程名「精勤樓」指新建先鋒大樓；不能與已拆的舊精勤樓／慧樓另外重複計算。

模型單位為**毫米**，含底座 **106.85 × 53.42 × 150.00 mm**，獨立比例。照片目測近似，不是測繪或工程圖；全棟65.7公尺高度資料不構成本局部模型的精確比例保證。

## 實際 STL 預覽

頂視圖（歷史檔案留存，不作本頁預覽） · 北向正立面（歷史檔案留存，不作本頁預覽）

## 特徵與簡化

- 八組縱向分節，九列突出遮陽盒；最上一列位於上方小窗帶，沒有另外增加一段高平牆。
- 大門前挑空柱廊、玻璃立面凹槽、入口雨庇、上方橫向大窗帶及陽臺邊。
- 西側近端懸挑箱、下方深凹露臺、稀疏小方窗與屋頂側框。
- 左端狹長高牆與縱向翼片。為避免細長懸空尖端，翼片加厚並縮至屋面線；這項列印簡化會減少實拍頂部高低差。
- 所有窗格為與牆連接的加粗浮雕／凹槽，非真實窗框厚度。遮陽百葉只做有實心背板的溝槽，不使用分離薄葉。
- 未建後半樓體、第二個較遠西側懸挑箱、完整屋頂光電與衛星設備、地下停車坡道、室內、植栽、校名字樣。後側低楼層照片只供參考，不能推定未見的整個背面。
- 截段深度、側凹空間與比例均為目測估計；平切背板不代表真實隔間。

## 檔案與重建

[model.stl](model.stl) · [scene.blend](scene.blend) · [build_model.py](build_model.py) · [requirements.txt](requirements.txt) · [sources.json](sources.json) · [原單色版 SHA256SUMS（舊版）](https://github.com/hplin50643/taiwan-buildings-3d/blob/140e60dfdad4512c5278e8f86814b6d81f37bc6d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80%EF%BC%88%E5%8D%97%E6%A0%A1%E5%8D%80%EF%BC%89/buildings/ntut-pioneer-north-section/SHA256SUMS) · [現行公開包 SHA256](PUBLIC-MODEL-SHA256SUMS)

scene.blend含交付STL的可編輯三角網格；參數重建來源為Python腳本。Python 3.12及Blender 4.3.2或相容版：

```sh
python -m pip install -r requirements.txt
python build_model.py
blender -b -t 2 -P render_preview.py
python validate_model.py
python check_layers.py
python check_thin_features.py
```

[網格及重建驗證](validation.json) · [全部0.2毫米輪廓](layer-check.json) · [0.8毫米輔助篩檢](thin-feature-check.json) · [QA摘要](qa-summary.json)

## 驗證與試印注意

- 原STL水密，法向／繞序一致，所有邊2面、每頂點link單環、單一連通表面，沒有分離浮件或額外內腔殼；最大尺寸150毫米。
- 獨立重建STL SHA一致；saved Blend與STL三角幾何一致。
- z=0.071毫米起每0.2毫米，共750層；所有輪廓degree2閉合且個別與組合Polygon均有效，未修補或跳過失敗。
- canonical-v3（fail-closed修訂）以0.8毫米參考寬度、1毫米層距篩檢；最大opening損失0.139%，0層超過1%。仍不是全面壁厚檢驗，窗格、框架及溝槽有縮尺限制。
- **底座朝下。門廊、雨庇、遮陽盒底部和懸挑箱需要在切片器中逐區檢查支撐與橋接。側露臺支撐移除需避開細框。**
- 本包沒有Cura／PrusaSlicer實際工具路徑，也未實體試印；不保證可印或不用支撐。切勿因網格閉合或篩檢無超標層而當成免支撐。

## 來源及權利

詳細來源與年代限制見[sources.json](sources.json)。使用原創參數幾何，未抓取第三方mesh。照片、圖說及建物名稱的權利仍屬各來源；本包只有來源連結與自己的STL渲染，不重新散布第三方照片或PDF。

## 輔助篩檢程式修訂

2026-10-13：check_thin_features.py採同一canonical-v3 fail-closed版本，僅將舊v2對無效組合Polygon的buffer(0)修補改成assert立即失敗。全部層重跑exit0，數值報告與原版逐字節相同，這4件沒有觸發原修補分支。STL、OBJ、Blend、建模來源、逐0.2毫米輪廓與幾何驗證檔完全不变。本修訂不增加任何可列印保證。
