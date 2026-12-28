# 臺大醫學人文博物館中央樓與西翼：現行 9 材質外觀版

沿用原 **6,292 三角面／3,130 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
|[<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 |[<img src="display/rear-640.webp" alt="背牆中性（屋面有來源支持）" width="240">](previews/rear.webp)<br>背牆中性（屋面有來源支持） | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="頂視" width="240">](previews/top.webp)<br>頂視 |  |  |

[表面色 3MF](medical-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自查看 [醫學人文博物館官方介紹](https://homepage.ntu.edu.tw/~ntummh/) 的 [中央立面](https://homepage.ntu.edu.tw/~ntummh/images/visit_pic.png)，以及原攝影者 [Just a Balcony：2023 發表之照片系列](https://justabalcony.blogspot.com/2023/05/just-old_18.html) 的屋頂俯視、西翼與端面照片。**發表年份不是已核實拍攝日期**，不宣稱 2026 現況。各原始影像網址與本地核對雜湊列在來源 QA；第三方照片不隨包散布。

- 原幾何只有保留中央樓、西翼／西向折返與小東段，不是完整歷史校舍。原俯視可登錄的連接屋面為低彩度薄荷綠金屬板代理，**不是灰瓦**；原平頂化屋脊一併同色，但不增添金屬板縫、煙囪或舊塔樓。
- 中央原前山牆磚紅棕色、原圓章邊框及凹背淺色；照片圓章看似實心，原網格凹槽保持原狀，不能改成黑洞，也不新增符號。未分離的山牆外緣不畫假白框，保留原簡化輪廓。
- 中央原上層三拱窗的既有梃條棕色、凹背低彩度玻璃，柱、拱圈與層帶奶白；可分離的上層牆面磚色。實際窄拱周磚／白邊界不完全由原三角面分離，保留未分離面之保守底色，不宣稱逐飾條復原。
- **下層拱廊及西翼凹格是廊道，不是玻璃窗**。它們的簡化後壁與原柱／內緣保持暖奶白，不烘焙成黑影。西翼已有層帶灰色；實際低石基沒有獨立完整原面域，因此不另畫假高度邊界。
- 西折返外牆、後牆及其他未登錄牆面中性；端面照片只核對材質類別，不當作整棟後面已見。原模型缺少後方門窗，不新增。展示底板不是現地地坪。
- 顏色未校準，不複製樹影、雨痕、冷氣、欄杆、字樣、路面或周遭建築；原 STL 的尺度、構件厚化及簡化均保留。

[原幾何與來源界線](../README.md) · [本次來源覆核](qa/source-review.json)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行逐檔 SHA-256](SHA256SUMS) · [固定歷史清單（非現版）](https://github.com/hplin50643/taiwan-buildings-3d/blob/9f11a8a5a29a6b5319930f33bdc3ec128e4f267e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E5%9F%8E%E4%B8%AD%E6%A0%A1%E5%8D%80/buildings/ntu-medical-humanities-museum/appearance/SHA256SUMS)

[交換／拓撲 QA（現版）](qa-step-continuation/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯（現版）](qa-step-continuation/scene-validation.json) · [渲染記錄（現版）](qa-step-continuation/render-manifest.json) · [歷史版獨立重建](https://github.com/hplin50643/taiwan-buildings-3d/blob/9f11a8a5a29a6b5319930f33bdc3ec128e4f267e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E5%9F%8E%E4%B8%AD%E6%A0%A1%E5%8D%80/buildings/ntu-medical-humanities-museum/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 124 × 55 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是分色封閉實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。


## 2026-11-14 有限外觀修正｜模型交付版
僅中央階下4級踏面及前立面8完整域16面改近似灰#8B928B/.88，其餘6276面及原8材保持。原5級及尺寸是粗代理，排最上級、側裙、後立與平台；最高本次踏面止y−26.25，不補幾何缺口。只原中央樓與西翼，不擴完整歷史校舍。既有薄荷綠屋面、奶白廊面保持，廊道非玻璃。來源發表年與EXIF不當現況證明。
現版共9種材質（含本次新增灰族）；原 5 種材質與原中性範圍為早期版描述，本次只以本節明列的有限面域更新。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

## 展示圖與校驗

四張圖已從現行外觀模型重繪核對。點縮圖可放大為無失真原尺寸 WebP；[圖片校驗與固定歷史來源](display/preview-proof.json)記錄原 PNG 和像素雜湊。重繪請在暫存副本執行，生成的 PNG 不需提交。在本資料夾可用 `sha256sum -c SHA256SUMS`；安裝 Pillow 後可執行 `python verify_display.py` 驗證圖片。
