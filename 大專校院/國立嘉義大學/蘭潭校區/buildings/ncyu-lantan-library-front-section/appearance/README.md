# 嘉大蘭潭圖資前棟截段 — 雙端上圓筒與錐頂限域配色

本層僅為既有前棟截段的附加材質，不是完整館舍；背緣是人為截斷，不是真實後牆。原 STL bytes、6510 三角座標及面序完全不變，沒有移點、切面或新增幾何，不增加模型套數。

依官方正面照片（拍攝日未知）及官方斜角照片（EXIF Original/Digitized、XMP CreateDate 為 2018-05-30），僅對雙端上圓筒前半外皮 264 面使用暖白 #DDDCD2，前半錐屋面 128 面使用銀灰 #969DA0。共 392 個完整原面約 688.827637 mm²。兩筒中心 (-62,-4)/(62,-4) mm，採原 64 邊柱/錐每扇段支承平面與全部三頂點判定，且 y≤-4；白筒 z47–60.2，錐頂 z60.2–66.2。不是 bbox 或面心選面。側面及頂視可見的前後半色界是證據範圍邊界，不是真實建築材料接縫。

其餘 6118 面 #AAA79F 為未確認中性代理，不代表實景色；包括兩筒背半、灰環帶、窗洞及回折、水平頂盤、下筒磚面、主樓混界立面、中央窗及屋頂。色值為不透明、非鏡面視覺代理，非官方色號或測色。主立面紅磚與白窗框混界、中央窗白色不透明細格沒有足夠幾何分材界，不整面紅牆/綠玻璃。

原窗孔、柱柵、錐頂比例與截段尺寸仍是近似，不宣稱逐格測繪、完整復原或 2026 現況。未做實體列印，原歷史製造 QA 不重算。

## 檔案
- [彩色 3MF](ncyu-lantan-library-front-section-appearance.3mf)、[Blender](scene.blend)
- [色票](palette.json)、[原面對照](face-materials.json)
- 五圖：[正斜](previews/front.webp)、[後斜](previews/rear.webp)、[正立](previews/elevation.webp)、[側面](previews/side.webp)、[頂面](previews/top.webp)
- [來源](SOURCES.md)、[許可](LICENSE-NOTICE.md)

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![圖資前棟截段雙端上圓筒與錐頂前半配色代理](display/front-640.webp)](previews/front.webp)<br>圖資前棟截段雙端上圓筒與錐頂前半配色代理 | [![後斜（人為截斷面）](display/rear-640.webp)](previews/rear.webp)<br>後斜（人為截斷面） | [![正立面](display/elevation-640.webp)](previews/elevation.webp)<br>正立面 |
| [![側面](display/side-640.webp)](previews/side.webp)<br>側面 | [![俯視](display/top-640.webp)](previews/top.webp)<br>俯視 |  |

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](display/preview-proof.json)。

原 model.stl 與 appearance 同父層。Python（numpy 2.3.5、lib3mf 2.5.0）依序執行 source/build_appearance.py、source/verify_exchange.py、source/verify_material_boundaries.py；Blender 4.3.2 執行 source/render_appearance.py、source/verify_scene.py。乾淨重建核 3MF、面域映射與五張無失真 WebP 的 RGBA；Blend 核語義，不宣稱二進位確定性。驗證含 strict lib3mf 真材質修改存讀、Blender 真材質/頂點修改存讀及重開渲染。

## 2026-11-13 有限外觀修正｜模型交付版
兩翼原簷前垂直整矩形共4面0→既有warmwhite1；6510面geometry/order保持，其餘6506面/3材不變。白268、銀灰128、中性6114。全三角原box支承，不切新界；原厚度/位置/中央翼交會粗代理，非與圓筒相同磚產品或精測色。不頂底/側返/灰壓頂/下灰帶/玻璃/中央牆。原前截段與照片日期限制保留。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

在暫存副本的模型根目錄先建立 `appearance/qa-fascia-continuation`，再執行下列重繪核對。請在暫存副本從模型根目錄以 Blender 4.3.2 執行 `appearance/source/render_appearance.py`，再用發布版的 `python appearance/verify_display.py --replay <暫存 appearance 目錄>`（需 Pillow）核對無失真 WebP 的 RGBA；重繪的中間 PNG 不入庫。 [轉換前說明與原 PNG 紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21fbb1ea73958e76f9a8f0f00df6c32ae4df2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%98%89%E7%BE%A9%E5%A4%A7%E5%AD%B8/%E8%98%AD%E6%BD%AD%E6%A0%A1%E5%8D%80/buildings/ncyu-lantan-library-front-section/appearance/README.md)。

[舊版校驗表](https://github.com/hplin50643/taiwan-buildings-3d/blob/acc21fbb1ea73958e76f9a8f0f00df6c32ae4df2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%98%89%E7%BE%A9%E5%A4%A7%E5%AD%B8/%E8%98%AD%E6%BD%AD%E6%A0%A1%E5%8D%80/buildings/ncyu-lantan-library-front-section/appearance/SHA256SUMS)。
