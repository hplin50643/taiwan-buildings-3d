## 本次低磚盒兩端補色（同構件推估）

本版只新增右側下部凸磚盒的兩個完整垂直端面，共23個原中性三角（前端12面、後端11面）：y=-10及y=26，x=50..54、z=11..32，沿用外側既有橘紅磚代理 `#AD7559`。**這是同構件材料延續推估，沒有新增端面照片證據，不稱2026現況或精測材質。**

原5,370面／2,659頂點、座標與面序完整保留，其餘5,347面材質不變；所有原彩面含原24面屋頂遮陽灰色保持。主牆及上橫框跨未分界的混材，不延伸整牆；入口深背、窗凹背、陽台、屋頂與基座不動。不切面、不加分界，未做實體試印；原235層薄篩警戒與細窗格製造限制照舊。

本版稽核 `qa-continuous-walls/`；舊 `qa/`、`qa-shade-continuation/` 及下方說明為歷史紀錄，中性範圍只改上述23面。重建 `python appearance/source/build_continuous_walls.py`；交換 `python appearance/source/verify_continuous_exchange.py`；四原視角／場景 `blender -b --python appearance/source/render_continuous_walls.py`；回讀 `blender -b --python appearance/source/verify_continuous_scene.py`。舊build_appearance.py不能替代新命令。ZIP無第三方照片。

# 清華台達館：六材質外觀版

沿用原 **5,370 三角面／2,659 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![正面與來源支持區域](../display/front-640.webp)](../display/front.webp)<br>正面與來源支持區域 | [![未知背牆及屋頂保持中性](../display/rear-640.webp)](../display/rear.webp)<br>未知背牆及屋頂保持中性 | [![正立面](../display/elevation-640.webp)](../display/elevation.webp)<br>正立面 |
| [![頂視](../display/top-640.webp)](../display/top.webp)<br>頂視 |  |  |

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](display/preview-proof.json)。

[表面色 3MF](nthudelta-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

親自核對清華官方[校友介紹頁](https://alumni.site.nthu.edu.tw/p/404-1346-115103.php?Lang=zh-tw)、[近照](https://alumni.site.nthu.edu.tw/var/file/346/1346/img/2899/160333905.jpg)、[完整斜照](https://alumni.site.nthu.edu.tw/var/file/346/1346/img/2899/131303382.jpg)及[電機系照](https://dee.site.nthu.edu.tw/var/file/175/1175/img/2260/252460815.jpg)。後兩張為相近角度不同檔案，不當兩個獨立立面；三照皆無 EXIF 拍攝日，不從檔名推年份，不稱 2026 現況。[來源覆核與雜湊](qa/source-review.json)，原圖不入包。

- 原突框兩直柱**完整向外正面**淡粉米磁磚色，凹入陽台背不當玻璃。頂橫框實景上緣有灰色帶但原面未分界，因此頂橫框及上接柱段保持中性，不整塊染粉。
- 入口原外紅框與右側低盒外面橘紅磚代理；空白字柱同色，不增「台達館」文字。入口大凹背包含實景另有的白門廊，但模型缺少此白構件，故整片背中性而非全玻璃。
- 原中央灰圓柱、右陽台板灰色；既有陽台欄只用灰代理，不增玻璃小片。只有離散真窗凹背灰綠，原窗格銀灰；中央橫窗間實裙及陽台深背中性，不混成玻璃帷幕。
- 主前側牆混合米白／桃色／下部灰帶而沒有完整分面，全保持中性。屋頂、背面和未註冊部分中性，頂部細構件不當 PV；原階梯灰色，不塗無分界草地。
- 原 STL 位元、面序及歷史 v2 QA 保持，**既有 235 層薄篩警戒仍存在**；0.7mm／0.8mm 附牆窗格可能合併或漏印，須實際切片。本配色不修幾何、不表示製造放行，也未實體試印。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[逐檔 SHA256](SHA256SUMS)

[交換／拓撲 QA](qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[Blender 存讀與編輯](qa/scene-validation.json) · [原版渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/1c2ba0fcc347f1b3cb3defcce5bc2f541fb060ac/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-delta-hall/appearance/qa/render-manifest.json) · [獨立重建](qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 120 × 107 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

## 2026-11-14 有限外觀修正｜模型交付版
僅原y−35.5、z101..102.5屋頂前框12段完整垂直矩形24面改近似灰#92968D/.88，其餘5346面及原6材不變。原實條半深埋入主頂，分段數與尺寸是粗代理，不修成實景開放框；不延頂底、橫肋端、側翼及屋頂。相近角度兩照不當獨立立面證據，拍年未核。原235層薄篩警戒及0.7/0.8mm附牆窗格限制保留。
現版共7種材質（含本次新增灰族）；上方舊材質總數及原中性範圍是歷史版描述，本次只以本節明列的有限面域更新。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

請在暫存副本從模型根目錄以 Blender 4.3.2 執行 `appearance/source/render_continuous_walls.py`，再用發布版的 `python appearance/verify_display.py --replay <暫存 appearance 目錄>`（需 Pillow）核對無失真 WebP 的 RGBA；重繪的中間 PNG 不入庫。 [轉換前說明與原 PNG 紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/1c2ba0fcc347f1b3cb3defcce5bc2f541fb060ac/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-delta-hall/appearance/README.md)。
