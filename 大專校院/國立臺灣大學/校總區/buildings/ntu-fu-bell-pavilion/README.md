# 國立臺灣大學｜傅鐘鐘亭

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

[<img src="../../../../../docs/display/table-thumbnails/a484a4cec2e064abb63df3c6.webp" alt="傅鐘鐘亭模型：正面斜視" width="240">](display/full/front.webp)<br>**正面斜視**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1e7f75486486e168a01cf091.webp" alt="傅鐘鐘亭模型：背面斜視" width="240">](display/full/rear.webp)<br>**背面斜視**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b21ba9bb7a235ab6b817a323.webp" alt="傅鐘鐘亭模型：正立面" width="240">](display/full/elevation.webp)<br>**正立面**

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/2e5459157d1593c460559b62.webp" alt="傅鐘鐘亭模型：左斜視" width="240">](display/full/left_oblique.webp)<br>**左斜視**

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9e4ee79ee17cad02b3b87c8b.webp" alt="傅鐘鐘亭模型：俯視" width="240">](display/full/top.webp)<br>**俯視**

</td>
<td width="33.33%" align="center">

&nbsp;

</td>
</tr>
</tbody>
</table>

點選縮圖可開啟 1200×1200 原尺寸無損 WebP。[原始 PNG 歷史存檔](https://github.com/hplin50643/taiwan-buildings-3d/tree/bc0c71c33c20692dc98a0ed9488f4612c48d0689/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-fu-bell-pavilion/previews)保留原始位元組；[簽核時的模型說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/5354ee826e3c86c78b7a437c5a225f45ccb56a22/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-fu-bell-pavilion/README.md)與小圖不變。

**2005–2021 歷史外觀近似・完整有限範圍鐘亭・彩色可編輯模型**。不是現況測繪，也尚未實體列印。


| 檔案 | 用途 |
|---|---|
| [scene.blend](scene.blend) | 五材質可編輯 Blender 場景 |
| [model.3mf](model.3mf) | 毫米單位、逐三角形顯示材質；不是多擠出頭配置 |
| [model.stl](model.stl) | 單一連通封閉幾何，STL 本身無色 |
| [build_model.py](build_model.py) | 可重建參數化原始碼 |
| [SOURCES.md](SOURCES.md) / [QA.md](QA.md) | 來源、近似、製造警告及數位檢查 |

尺寸約 **102 × 102 × 154.86 mm**。保留四放射內彎柱、兩組雙環、圓形吊盤與銅鐘、圓台、八支短石柱及四向階梯。三外露踏面＋平台頂面為第四級的模型解讀，不是實測。

**列印注意：需要自行檢查支撐與方向。** 懸鐘、圓盤底、環桿與上彎柱具有大幅懸空；高細柱仍可能脆弱。原始切片在曲柱最高端最後兩個檢查平面出現 0.8 mm 侵蝕警告，完整保留，不宣稱薄壁全面合格或免支撐。最底 2 mm 中性圓底為人為展示支承。

## 重建
歷史建模依賴見 requirements.txt；[已驗證重建環境](requirements-rebuild.txt)可在獨立目錄重建同一模型及五張歷史 PNG，保留已交付檔案不覆寫。裝好 Blender 4.3.2 與 Python 套件後：

```sh
python verify_package.py
python verify_full_webp.py --strict-retired
python rebuild.py --output ../fu-bell-rebuild-new --blender blender --threads 6
blender -b -t 6 --python-exit-code 1 --python verify_render.py
```

[現行校驗表](SHA256SUMS) · [全尺寸無損圖校驗](verify_full_webp.py)。原拓樸、局部特徵、場景、交換及來源報告不變。舊校方資料和全國圖鑑發表紀錄仍記當時的 PNG 路徑及雜湊，非現行校驗清單；交換驗證需 lib3mf SDK。數位檢查不等於實體製造認證。
