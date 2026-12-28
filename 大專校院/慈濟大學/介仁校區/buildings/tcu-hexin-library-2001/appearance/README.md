# 慈濟大學介仁校區合心樓2A：有限原窗面玻璃代理外觀

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="北正面" width="240">](previews/front.webp)<br>北正面 | [<img src="display/left-640.webp" alt="左側" width="240">](previews/left.webp)<br>左側 | [<img src="display/right-640.webp" alt="右側" width="240">](previews/right.webp)<br>右側 |
| [<img src="display/rear-640.webp" alt="南背面" width="240">](previews/rear.webp)<br>南背面 | [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](display/preview-proof.json)。

## 本次南側窄窗帶原背面玻璃代理補色

將原南側長窗下方窄窗帶的 9 個完整窗背矩形／18 個原中性三角延用既有不透明玻璃代理槽 3。原 228 個玻璃代理面、84 個底座面及全部未變更理由保留；其餘 8,706 面不變。原 8,724 面／4,348 點、STL 位元、座標與面序不變；現在中性 8,394、原槽 1 仍未使用、底座 84、玻璃代理 246。

只取生成器局部 y=4.5、x=7…31、z=8.1…8.85 的九格原背面，依原比例 150/96、Y 鏡射與 z+2 轉為世界 y=−7.03125 mm、向 −Y 外法向。每面三頂點皆在有限矩形域，18 面合計 41.015625 mm² 與解析面積完全相同；8 支原窄梃、框、窗洞回邊、牆及上長窗均排除，不新增、切面或修復原窗數。

本輪親看官方北照與南照，南側照片可辨上長窗下的深色窄窗帶，支持相同既有不透明玻璃代理，不代表量測反射／透射或逐格像素配準。9 格與窗形是原近似模型。北末兩 facet、北最低不透明帶、東短端、D/E 翼、屋頂及省略西窗仍不推色。2001-06-03 是落成、2007-09 是圖書館啟用，不是來源攝影日期或當年外觀快照；照片年代未獨立核實，非 2026 現況，沒有實體試印。照片留私人研究，不入公開包。

**原 Blender 三槽材質 datablock、linear RGBA、use_nodes 與未使用槽 1 精確保留**，只沿用先前新增玻璃代理。3MF 為規格 8-bit sRGB 近似，不能把它當原線性色位元完全相同。新渲染器從根 `scene.blend` 載入原材質；該根檔保持原 Git bytes，與 `appearance/scene.blend` 新外觀檔不同。歷史製造／薄部例外警示全部留存，不重算或洗白。

場景僅同步更新 limitations 與 evidence 的面數文字（玻璃228→246、中性8412→8394）；其餘原屬性、材質與幾何不變。

新版 QA 在 `qa-continuous-walls/`，歷史 QA、`source-manifest.json` 與 `SHA256SUMS.txt` 留存作歷史記錄；本次用 `appearance/SHA256SUMS`、根 `PUBLIC-MODEL-SHA256SUMS`。重建 `python appearance/source/build_continuous_walls.py`；交換驗證 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景驗證 `blender -b --python appearance/source/verify_continuous_scene.py`。ZIP 含原 STL、原根 scene.blend、建模程式、原材質與選取域，不含照片。原歷史 render_appearance.py 的original-scene.blend路徑不作新版入口，請使用上述新版程式。

## 前版說明與保留限制

既有模型的有限辨識改善，不是新增建築或全樓彩色復原。僅228個完整原面／458.74519952540334 mm²：北側西／中央前三facet的上部玻璃背面160面，南側上橫窗背面68面。原8412中性面與84底座面及原材質保留，原unused槽1亦保留；原包不是全中性mono。

- [3MF](tcu-hexin-library-2001-appearance.3mf)：原8724三角／4348頂點，原面有向與原座標exact；4材質槽中原槽1未用。
- [Blender](scene.blend)：附加實際原Blend材質datablock，精確保留原三槽與其linear RGBA／use_nodes；僅新增不透明玻璃代理。3MF規格displaycolor為8-bit sRGB，因此原linear色作最近8-bit轉換，並非實景新判色；未改原84底座與8412中性面指派。
- [北正面](previews/front.webp)・[左側](previews/left.webp)・[右側](previews/right.webp)・[南背面](previews/rear.webp)・[俯視](previews/top.webp)
- [可重建來源ZIP](rebuild-source.zip)：解壓後依序執行appearance/source/build_appearance.py、verify_exchange.py，再用Blender --background --python執行render_appearance.py、verify_scene.py。numpy、lib3mf2.5.0、Blender4.3.2；保留同層model.stl與original-scene.blend。

## 明確範圍與有限收益
全三頂點有限平面／弦域及實叉積世界外法向驗證81域，local容差3e-5；逆原scale150/96、Y鏡射、z+2。禁止centroid代替、不切三角、不增幾何、不染黑牆。北x5..26是已見連續玻璃材質的保守內縮，非精確攝影測繪、facet對像素配準或真實材料縫。最後兩北facet、東短端、北最低不透明帶4.4..6.2、D/E翼、南中窄窗、框、屋頂、底座等均不新染。292面探索案與第四facet64面不適用。色／中性界線表達證據界限而不是建材接縫。北格網及南長窗辨識有所改善，不能誇大為全樓外觀還原。代理RGB未量測，不重建透明或反射。

## 原幾何與製造限制
全36原件另存私有原始完整備份，原STL／Blend／所有QA位元保留。原圖像近似非測繪，2001-06-03落成與2007-09圖書館啟用不同。原2018／2024正射、2018-12 StreetView與2025校圖僅原歷史聲稱，本輪未新取得或實看；屋頂視差、估高、F/G小院與低屋頂未知保守實心、西窗省略等照留。

原QA passed=true；歷史文字248柱角樣本待獨立裁決與後來README限定例外接受兩者完整保留，不以舊pending作本次判決也不洗白。135層／429原Polygon零分裂消失；248＝8柱×31樣本而非248柱。局部開口最大損失3.1049165690321003%、保留96.8950834309679%，真0.41mm角區例外；全層max0.10660618049312231%不能取代局部警示。柱normal最小2.109375mm、root z0..27mm。局部skin normal12.25mm／ceiling3.125mm；220角面×7＝1540樣本local normal31.71732mm。背靠浮雕edge-side0.390625mm仍在；inward-root32.035931mm（原README獨立normalized-direction32.0359322）是不同方向，不是全域最小壁厚證明。任意縮放、懸垂支撐、噴嘴解析度、無完整切片路徑／自交證明與未實印限制照留，本次不重跑製造QA、不保證可印。

交付幾何exact；隔離SDK編輯另存副本會有float32微量化，QA列實測誤差，不宣稱該副本位元不變。Blend及3MF皆實改頂點與材質、保存／重開；5全物件圖及解壓源實建驗證另見qa。技術完成不等於第三方權利清除。

來源與權利見[SOURCES.md](SOURCES.md)、[LICENSE-NOTICE.md](LICENSE-NOTICE.md)；不嵌來源照片或貼圖。

請在暫存副本從模型根目錄以 Blender 4.3.2 執行 `appearance/source/render_continuous_walls.py`，再用發布版的 `python appearance/verify_display.py --replay <暫存 appearance 目錄>`（需 Pillow）核對無失真 WebP 的 RGBA。現行 `appearance/source/verify_continuous_scene.py` 也以 WebP 像素驗證，不提交重繪的中間 PNG。 [遷移前說明與驗證紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/173b2e9b555667c3fe2bd293e1752f2319130482/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%85%88%E6%BF%9F%E5%A4%A7%E5%AD%B8/%E4%BB%8B%E4%BB%81%E6%A0%A1%E5%8D%80/buildings/tcu-hexin-library-2001/appearance/README.md)。
