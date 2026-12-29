# 東海大學東美亭｜歷史照片外觀近似模型

## 模型預覽

縮圖採 WebP；點圖可開啟原尺寸無失真 WebP。原始 PNG 僅保存在下方連結的固定歷史版本，供核對。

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

[<img src="../../../../../docs/display/table-thumbnails/954291c2dbaa54d30fcfd394.webp" alt="真實最終網格前斜視" width="240">](previews/front.webp)<br>真實最終網格前斜視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/72c5405f8d83b880460fb85d.webp" alt="後方透視" width="240">](previews/rear.webp)<br>後方透視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/c865a72b37cb546cb7e7d980.webp" alt="開放長邊立面" width="240">](previews/elevation.webp)<br>開放長邊立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/b995d9d98eb3832ba4ac2913.webp" alt="屋頂俯視" width="240">](previews/top.webp)<br>屋頂俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/41c479ec61b667dcf6e9da28.webp" alt="短邊月洞正立面" width="240">](previews/left_oblique.webp)<br>短邊月洞正立面

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

以東海大學官方牧場相簿與兩位獨立攝影者的2017–2019照片，建立東海湖旁的**完整東美亭外觀**，不是金門同名八角亭，也不是東海兩座鐘樓。校區沿用既有圖鑑「校本部」分類；活動頁亦稱二校東美亭。

## 交付內容
- `model.stl`：單一閉合連通網格，毫米；無色。
- `model.3mf`：相同三角面與座標、6組逐面可編輯顏色；顏色不是已設定的實體耗材／多料列印配置。
- `scene.blend`：同一真實網格、可編輯材質、燈光與相機；無參考照片、貼圖、外部依賴或嵌入執行腳本。
- `previews/`：五張1200×1200無失真 WebP，與原生 PNG 的 RGBA 像素完全相同；上方點圖可開啟全尺寸。短邊月洞是正立面，保留原機器鍵名 `left_oblique`。沒有使用 AI 想像圖片代替網格預覽。
- `build_model.py`、`render_model.py`、`rebuild.py`：參數幾何、實際網格渲染、隔離重建比對。
- `qa*`與`verify_*.py`：原始拓樸、切層、局部負空間／薄件、交換格式、材質改色重存、渲染和重建紀錄。

## 外觀與推估邊界
兩端橘色格狀磁磚月洞牆、四角奶白支柱、兩側無中央柱的開放長邊、曲線雙坡橘瓦頂、白色彎曲山牆緣、山牆小圓洞、圓角階梯面板周圍真正的空隙、局部紅色三級平台均有照片依據。月洞開到地面，周邊狹縫保持中空，未把透空處填牆。頂部以規則39道瓦肋及簡化瓦縫呈現，並非逐片復原。

展示尺寸176×114×80.300mm，**全部長度、曲線、厚度和平台邊界是照片比例推估，沒有測量比例或圖說**。面板2.8mm、屋頂垂直厚2.5mm等為展示/製作近似；四角腳座、梁端和接合均簡化。另一端小圓洞與第二面無字匾額採對稱推估；牌匾原文不可辨識所以留白。未建湖面、島岸、樹木、整段步道或夜景前景大階梯。

**這不是實印驗證或免支撐保證。**屋頂下緣、飛簷、月洞拱冠、小圓洞、梁與懸掛牌匾需支撐／擺向評估；瓦肋與浮雕可能小於實際機器可可靠解析的細節。全部薄件警告保留於QA，不因網格閉合而宣稱可直接印。

## 重建
需Python套件`requirements.txt`及Blender4.3.2（驗證版本）。
```sh
python -m pip install -r requirements.txt
python verify_package.py
blender -b -t 2 --python-exit-code 1 --python verify_render.py
python rebuild.py --output ../rebuilt-dongmei --threads 2
```
重建比對 STL、3MF、mesh/palette 和五張原生 PNG 的完整位元組；PNG 只在新的重建目錄暫存輸出，並與現行全尺寸 WebP 做 RGBA 比對，不覆寫原簽核。原 PNG 及校驗紀錄在[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/20ffd380182f97b27c2bab655c5842bf1ddc08d0/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%9D%B1%E6%B5%B7%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/thu-dongmei-pavilion)保存。Blend 容器本身不要求跨次位元組一致，但幾何、材質與重新渲染已驗證。修改模型後須重作來源終審及hash報告，不能繼續使用原QA當成新版證據。詳見[SOURCES](SOURCES.md)與[QA](QA.md)。

[STL](model.stl) · [3MF](model.3mf) · [Blender](scene.blend) · [現行檔案 SHA-256](SHA256SUMS) · [全尺寸及歷史原圖核對](display/lossless-proof.json) · [既有代表縮圖歷史紀錄](display/preview-proof.json)。
