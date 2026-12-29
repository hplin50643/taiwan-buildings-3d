# 屏東大學五育樓｜玻璃、入口屋坡與山牆有限配色

沿用原 **10,738 三角面／5,353 頂點**，不改原 STL 位元、座標、面序或幾何；這是既有模型外觀改版，不增加模型包數。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背向：來源支持後幕牆" width="240">](previews/rear.webp)<br>背向：來源支持後幕牆 | [<img src="display/elevation-640.webp" alt="正立面" width="240">](previews/elevation.webp)<br>正立面 |
| [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 | [<img src="display/courtyard-gable-640.webp" alt="中庭側入口山牆細部" width="240">](previews/courtyard-gable.webp)<br>中庭側入口山牆細部 |  |

現行 WebP 大圖與本版模型重新渲染的 RGBA 像素及尺寸一致；可點縮圖放大。[校驗資料](display/preview-proof.json)區分前版歷史 PNG 與本版五視角。 [本版重繪紀錄](display/render-replay.json) · [本版場景核驗](display/scene-replay.json)記錄來源 PNG 的尺寸與檔案雜湊。若需重建畫面，先複製整套至暫存，在暫存的模型根目錄執行原渲染命令，再從現行發布的 appearance 目錄執行 `python verify_display.py --replay <暫存的appearance目錄>`（需 Pillow）。中間 PNG 不必加入儲存庫。

[表面色 3MF](nptuwuyu-appearance.3mf) · [可編輯 Blender](scene.blend) · [材質色表](palette.json) · [逐面指派與依據](face-materials.json) · [原 STL](../model.stl)

## 來源與配色邊界

這是**玻璃窗凹、入口屋坡與山牆局部配色**，不是全棟材質還原。親看屏東大學八張完整官方實拍、原單色網格與生成器。[各照精確 URL、SHA 與 Original／修改欄](qa/source-review.json)。兩張整體照相機 Original 為 2002-05-16，近中庭與高處屋頂照為 2016-10-23，另有照片修改欄為 2019 年；這是跨年來源研究，不把修改日當拍攝日，也不宣稱 2026 現況或單一日期重建。時間戳是相機檔案中繼資料，未獨立鑑定真實攝影時間。照片僅私有研究，不入公開包。

- 正中央上下兩大片、後中央高窗與後半圓鼓體上部原凹面採低飽和藍綠幕牆代理。前中央兩短排普通窗另採灰綠，不混作一大片幕牆。半圓鼓體只有 z54–85 的內曲面直立面著色，不延伸到實牆基腳或凹洞上下水平面。
- 兩塔朝中庭的真凹底採同類藍綠幕牆代理，包含來源可見不透明窗裙，並不宣稱整面透明。少量上層分離的前／側普通窗凹底灰綠，未新增細窗梃。前入口小屋雙坡頂依高處照片採銀灰金屬代理，山牆與屋底不染屋面色。
- [校方從高處俯看中庭的照片](https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_6719875_38802.jpg)直接拍到銀灰入口屋坡下方的中庭側三角山牆。只有模型 +Y、y = −26.5 mm 的單一原三角面（0 起算第 4061 面）沿用外側山牆的灰石觀感代理色，沒有新設材質。這是約略外觀，不是實測色或石種認定；陰影不作色票。EXIF 原始欄 2016-10-23 未獨立鑑定，2019 修改欄不作拍攝或建造年月。其餘回邊、下方開口、周圍牆面及原有浮凸細節不改。細部是從中庭向入口的特寫，不是全棟背向。
- 其他主石牆保留中性，避免原面跨色帶形成虛假的斜色界；並非聲稱石牆實景為此灰色。低前翼、側翼、底層開放走廊凹背、主樓中段陽台混牆與窗，全部中性。
- 肩部大凹格是百葉／通風與實面，不能全藍；塔頂大方框與中央山牆小框是通風或裝飾，保留中性。低窗、未註冊後窗、其他屋頂與庭院鋪面均未推色，不增草坪、雕塑或樹。
- 所有色面以原三角面完整頂點平面／半徑／角度／矩形範圍核對，不切面、不改外形、STL 或歷史 QA，未做實體列印測試。

[原幾何與歷史來源限制](../README.md)

## 重建與核驗

重繪只在暫存副本執行；先備妥 `appearance/previews` 與 `appearance/qa-gable-continuation` 資料夾，勿將輸出的 PNG 或場景覆寫至發布包。

安裝 [依賴](source/requirements.txt)，Blender 使用 4.3.2。由本資料夾上層提供原 model.stl：

1. `python appearance/source/build_appearance.py`
2. `python appearance/source/verify_exchange.py`
3. `blender -b -t 3 --python-exit-code 1 -P appearance/source/render_appearance.py`
4. `blender -b -t 3 --python-exit-code 1 -P appearance/source/verify_scene.py`

[獨立重建 ZIP](rebuild-source.zip)含原 STL、四支程式及依賴，不含第三方照片；不取代原建模腳本。[現行校驗](../PUBLIC-MODEL-SHA256SUMS) · [前版清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-wuyu-courtyard-complex/appearance/SHA256SUMS)

[前版交換／拓撲 QA](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-wuyu-courtyard-complex/appearance/qa/exchange-validation.json)核對原座標與面序、全部面材質、單連通、有向水密邊、頂點 link 單環、正體積與零退化／重複面；lib3mf 嚴格讀取零警告，實際編輯單材質再存讀，其他材質及面指派不變。SDK 六位小數量化誤差另列。

[現行 Blender 存讀與編輯](display/scene-replay.json) · [前版 PNG 渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-wuyu-courtyard-complex/appearance/qa/render-manifest.json) · [前版獨立重建紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21893a6982dea74c680deab9904ff1dffa3b8/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E6%B0%91%E7%94%9F%E6%A0%A1%E5%8D%80/buildings/nptu-wuyu-courtyard-complex/appearance/qa/rebuild-validation.json)

## 製造限制照舊

尺寸仍為 150 × 140 × 137.9 mm；原 STL、建模程式、場景及歷史 QA 保留。原層檢與薄特徵檢查本次未重跑，不能由材質 QA 代替。

3MF 是同一網格的表面色，不是各材質各自封閉的分色實體、切片專案、噴頭映射或 G-code。切片 GUI、多材料路徑與實體列印未測；柱頭、屋簷、窗框及薄邊仍須評估材料、支撐及拆除風險，沒有保證可印或免支撐。

## 前版記錄：2026-11-13 入口外側局部修正
### 五育樓入口小屋外側山牆灰石背景近似

官方來源原圖：
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_4540330_32180.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_1429563_32180.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_1191563_35036.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_9793379_35036.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_8432480_35036.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_5262381_35036.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_2215155_35036.jpg
https://gallery.nptu.edu.tw/var/file/37/1037/gallery/25/1925/gallery_1925_6719875_38802.jpg

前兩張整體照直接支持前山牆灰石表觀，當時末張高處中庭側山牆只作外側的輔證，不代替前向證據。僅原 y−61.5 的cap前矩形與gable三角聯集完整5面，0→新4 #B3B5AC/.88灰石背景近似，不認證石種、校準色或逐板還原。排銀色斜屋坡、其他簷緣、下方條帶牆與後向。

該前版原 10,738 面、面序與幾何不變；除外側五面外，其他面及原四材質在該版保持。原粗cap/gable尺寸、未建凸縫與細分材線、樹遮端點同構件有界推估明示，不稱逐點直見或測繪。主牆跨灰帶、屋頂深鋪面與淺女兒牆無原界，不整體統色。

2002/2016跨年來源與2019修改日期區分，EXIF未獨立認證，非2026現況或單一日期重建。歷史工程限制保留。
該前版交付採用當時已完成的模型與視角；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。
