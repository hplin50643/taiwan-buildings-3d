# 健行科技大學圖書館：東面窗背限域外觀層

既有模型的局部材質改善，新增模型套數為零，不修改原幾何；不是全館全彩復原，也不是2026現況調查。

- [雙材質3MF](uch-library-appearance.3mf) · [可編輯Blender](scene.blend) · [材質表](palette.json) · [逐面對照](face-materials.json)
- [正面](previews/front.webp) · [左面](previews/left.webp) · [右面](previews/right.webp) · [背面](previews/rear.webp) · [頂面](previews/top.webp)
- [來源與年代](SOURCES.md) · [授權說明](LICENSE-NOTICE.md) · [重建原始碼包](rebuild-source.zip)

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| 正面<br><img src="previews/front.webp" alt="正面" width="240"> | 左面<br><img src="previews/left.webp" alt="左面" width="240"> | 右面<br><img src="previews/right.webp" alt="右面" width="240"> |
| 背面<br><img src="previews/rear.webp" alt="背面" width="240"> | 頂面<br><img src="previews/top.webp" alt="頂面" width="240"> |  |

7180個原三角面保留座標與面序。僅官方照片支持的 +X 八組完整窗背104面（498.932503平方毫米）使用不透明低彩度灰藍代理材質；其餘7076面維持中性。八組為主體上層三組20/12/12、北半下層兩組8/8、南側凹陽臺真實窗背16、南側抬高翼兩組14/14。全部三頂點須落在同一有限平面範圍且實際叉積法向正確，不能以中心點選取、切面、重三角化或新增玻璃。陽臺空腔不是玻璃。

樓梯玻璃磚塔仍中性，不塗成深色玻璃窗；不透明牆、窗框、側壁、簷底、女兒牆、屋頂設備、西側半圓、北面、後面、底座及未知窗背均不染色。不把 +X 的照片證據鏡像到 -X。反射、百葉與陰影不構成新材質分區。色彩不是校色後的精準RGB，改善集中於東面局部窗背。

## 原始品質限制（本輪沒有修復）
原 strict 幾何QA仍為 false；保留693個 corner-loss polygons，以及作者76／獨立審查311條短 near-corner chords 的不同統計結果。外觀交換格式與材質檢核通過，不代表原模型全部QA通過、細節全準確、免支撐或可直接列印。沒有物理列印驗證。原始幾何、QA報告與例外保持不變。五地上層／兩地下層、T形抬高量體、柱墩、西側半圓、樓梯核心與北弧沿用既有模型；名義高度、北面開口、露臺及基地高程仍近似，不新增後側與屋頂來源閉合主張。

## 重建
原重建需要上層目錄的 `model.stl` 與 `source/requirements.txt` 的套件。`source/verify_scene.py` 會以原始正面 PNG 的位元組核對 Blender 存檔重開的渲染。從儲存庫根目錄依[歷史 QA 操作方式](../../../../../../tools/README.md#歷史-qa)在固定版本暫存副本執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/健行科技大學/校本部/buildings/uch-library" \
  --ref 890dca94c1eb400f9c280ab36e01c262c56120a6 \
  --cwd "大專校院/健行科技大學/校本部/buildings/uch-library/appearance" \
  -- sh -ec '
    python source/build_appearance.py
    python source/verify_exchange.py
    blender -b -P source/render_appearance.py
    blender -b -P source/verify_scene.py
'
```

五張歷史圖採固定 Cycles CPU／種子。原重建證據核對 3MF、面材對照、色表及五圖位元組，場景另核對頂點與材質。現行圖像依[WebP 發布與校驗](../../../../../../tools/README.md#webp-預覽發布與校驗)校驗。


## 2026-11-13 有限外觀修正｜模型交付版

在原104窗背維持不變下，僅東向南抬高翼完整62面補近似淺米磁磚背景 #CCC9BA/.88，其餘7014中性保持。全三角扣原窗洞/腰帶/梯核心交會，不切新界、不改幾何；不增加圖書館字樣/磚縫，不染頂底/轉角/玻璃磚塔。原strict=false及693 corner-loss、76或311短chord不同統計不改，沒有新製造或列印認證。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔與本說明；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。

> 現行預覽請依 [WebP 校驗](../../../../../../tools/README.md) 核對。涉及原始 PNG 或舊文件的 QA，請沿用各紀錄指定的固定版本。[本頁遷移前版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%81%A5%E8%A1%8C%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/uch-library/appearance/README.md)。
