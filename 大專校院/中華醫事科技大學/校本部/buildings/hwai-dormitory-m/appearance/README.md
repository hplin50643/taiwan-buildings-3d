# 中華醫事科技大學 M第二宿舍：中央正面限域外觀層

既有模型的局部材質改善，新增模型套數為零，不修改原幾何；不是整樓全彩復原，也不是2026現況調查。

- [三材質3MF](hwai-dormitory-m-appearance.3mf) · [可編輯Blender](scene.blend) · [材質表](palette.json) · [逐面對照](face-materials.json)
- [正面](previews/front.webp) · [左面](previews/left.webp) · [右面](previews/right.webp) · [背面](previews/rear.webp) · [頂面](previews/top.webp)
- [來源與年代](SOURCES.md) · [授權說明](LICENSE-NOTICE.md) · [重建原始碼包](rebuild-source.zip)

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](previews/front.webp)<br>正面 | [<img src="display/left-640.webp" alt="左面" width="240">](previews/left.webp)<br>左面 | [<img src="display/right-640.webp" alt="右面" width="240">](previews/right.webp)<br>右面 |
| [<img src="display/rear-640.webp" alt="背面" width="240">](previews/rear.webp)<br>背面 | [<img src="display/top-640.webp" alt="頂面" width="240">](previews/top.webp)<br>頂面 |  |

可點縮圖開啟無失真大圖；圖片與現行模型重繪的 RGBA 像素及尺寸一致。[校驗與歷史來源](display/preview-proof.json)。 [本版重繪紀錄](display/render-replay.json) · [本版場景核驗](display/scene-replay.json)。

5638個原三角面保留座標與面序，原STL bytes完全不動。僅官方照片支持的中央正面9組綠色不透明實腹120面（1235.871886平方毫米）及10組暗色窗背23面（1636.231700平方毫米）換材質；合計143面／2872.103586平方毫米，其餘5495面維持中性。全部三頂點須落在同一有限平面矩形，且實際叉積法向為 -Y；逐組驗證原canonical面序。不以中心點選取、切面、重三角化或新增玻璃。

綠實腹不是透明玻璃；暗窗背也使用不透明展示代理，不宣稱真實光學透明度。中央原有粗略窗格、上端分段與厚實浮雕完全不動，不是逐層精準復原。紅磚底層、窗框／豎梃、凹口側壁、相鄰牆、兩側小窗與陽臺、長側面窗、背面、右側、屋頂及底座皆中性；不把日照黃色當成牆漆色，不把前景另一棟樓混入。色彩未校色，不代表精確RGB或廠商色號。

## 原始包絡與製造限制
原模型依拼貼照片建立；原簡報遮住部分側面，深度／後側仍是近似包絡，未推造背窗。本輪雖看到抽出的完整照片，不擴大幾何或解除歷史限制。十層／地下一層依官方身份來源，不是測繪或完工證明。

原 validation.json、valid-sections.json、thin-feature-check.json 原樣保留：歷史拓撲／重建檢查通過，0.2mm共750有效截面；1mm取樣150層薄特徵篩查，超過1%開口損失層數為0，最大比例0.00031389285940666917。這些是歷史報告，不是本輪重新做製造QA，也不是完整壁厚或自交保證。陽臺、雨棚與屋簷可能需支撐；支撐不能取代噴嘴解析度。本輪交換材質與拓撲檢核不等於切片器、免支撐或實體試印驗證，不作建築施工用途。

## 重建

請在暫存副本重繪，先建立 appearance/previews 與 appearance/qa-step-continuation；中間 PNG 不加入儲存庫。從現行 appearance 執行 python verify_display.py --replay <暫存的appearance目錄>（需 Pillow），核對 RGBA 像素及尺寸。
在appearance上層保留原model.stl，安裝source/requirements.txt；執行 `python source/build_appearance.py`、`python source/verify_exchange.py`，再用 Blender 執行 `source/render_appearance.py` 與 `source/verify_scene.py`。固定Cycles CPU／種子生成五圖，PNG移除時間metadata；乾淨重建保留3MF、map、palette核對，五張展示改核對 RGBA 像素及尺寸，Blend比較真正頂點／材質語義，不宣稱Blend二進位一致。兩格式皆實際編輯材質存讀，Blend另實際編輯頂點存讀並從交付檔重新開啟、渲染，逐像素核對現行 WebP。

## 2026-11-13 有限外觀修正｜模型交付版
僅原四級入口階梯8個完整踏面/立面域的16原三角補近似灰#9B9B90（roughness 0.88）。原2643頂點、5638三角、三舊色及其他面不變；四級數目/尺寸是原代理近似，不是測繪或石材鑑定。2019 PDF輸出日不是攝影日。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。
