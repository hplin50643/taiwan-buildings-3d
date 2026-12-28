# 華醫 F 圖書館與 F1–F4 系館連體群：東端瓦帽歷史限域配色

本件仍是一件連體群，不是五件；G 食營系館排除。僅原 STL 東端截錐瓦帽朝東斜面 76 個完整三角面採紅褐色代理 #925A4E，其餘 5026 面維持中性 #AAA79F。不是全棟彩色復原，也不是 2026 現況。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="前東視角" width="240">](previews/front.webp)<br>前東視角 | [<img src="display/rear-640.webp" alt="後側保持中性" width="240">](previews/rear.webp)<br>後側保持中性 | [<img src="display/elevation-640.webp" alt="東向立面" width="240">](previews/elevation.webp)<br>東向立面 |
| [<img src="display/side-640.webp" alt="南側" width="240">](previews/side.webp)<br>南側 | [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |

可點縮圖開啟無失真大圖；圖片與現行模型重繪的 RGBA 像素及尺寸一致。[校驗與歷史來源](display/preview-proof.json)。 [本版重繪紀錄](display/render-replay.json) · [本版場景核驗](display/scene-replay.json)。

## 年代與限域
正面 Flickr 平台標示拍攝 2005-05-18 10:06:00，上傳 2013-07-24 08:25:56 UTC；相機時鐘未獨立校驗，不能把上傳日當拍攝日，亦不把同冊其他照片印日期套入。2024 官方耐震補強規劃後的完工與改色狀態未知，原模型之歷史缺口仍成立。本補充僅釐清該張正面照片的個別平台日期，不改寫原歷史 QA。

原截錐 center=(34,-49)，z=64..68.5，底半徑13、頂半徑9、72邊。每個完整三角面的三頂點須落同一原始有限斜 facet 且 x>=34；排除頂水平面、底面、西半面、白肩及其他坡頂，不切面、不按重心染色。五道深藍玻璃有細框與混合反射，而原模型未分出框，因此本次 HOLD、不塗。柱身、腰帶、門廊混合牆材、後翼/西脊/南坡均不擴張推色。中性代表未定，不是聲稱實景灰色。

照片為未校色色彩；無測色色票、瓦紋或照片貼圖。原截錐比例與實景不完全相同，保留原目估幾何，不宣稱精密復原。

## 檔案與重建

請在暫存副本重繪，先建立 appearance/previews 與 appearance/qa-wall-continuation；中間 PNG 不加入儲存庫。從現行 appearance 執行 python verify_display.py --replay <暫存的appearance目錄>（需 Pillow），核對 RGBA 像素及尺寸。
[彩色3MF](hwai-library-f-appearance.3mf) · [可編輯Blender](scene.blend) · [面材質表](face-materials.json) · [色盤](palette.json) · [來源](SOURCES.md) · [授權說明](LICENSE-NOTICE.md) · [完整重建來源ZIP](rebuild-source.zip) · [現行校驗](../PUBLIC-MODEL-SHA256SUMS) · [前版清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/b88bd0d59ecf92ef984ab4e93ccb94f04999e288/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E4%B8%AD%E8%8F%AF%E9%86%AB%E4%BA%8B%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hwai-library-departments-f/appearance/SHA256SUMS)

保留原 STL 全部座標、三角面順序、拓撲與尺寸102×150×70mm。`rebuild-source.zip`包含原 STL 與本配色程式；解壓後依 `appearance/source/requirements.txt` 安裝 Python 依賴，執行 build_appearance.py、verify_exchange.py、verify_material_boundaries.py，再以 Blender 4.3.2+ 執行 render_appearance.py 與 verify_scene.py。相對目錄為 model.stl 與 appearance/source/。

交換檢驗含 lib3mf strict 零警告、實際單材質修改/存檔/重開、原始座標面序精確比對；Blender 亦真修改材質存檔重開，檢查其他材質與幾何未變。乾淨重建保留3MF與maps原校驗，五張展示改核對RGBA像素及尺寸，Blend作語義比對而非binary決定性宣稱。原製造檢測未重算；未做切片器、FFF、多色列印或實體試印。本模型不供施工。

## 2026-11-13 有限外觀修正｜模型交付版

上文76面屬原紅瓦範圍，本次完整保留；另425面原南外牆完整域以新灰白#D1CEC2／roughness .88近似白磁磚背景，4601面仍中性。原35窗與35棚交面排除，窗背／百葉／棚面及其他牆面不改，保留原粗排窗及連體幾何。低段／遠段受樹及校門遮擋為同牆有界推估，非逐面測繪。四個其他頂／圓窗內緣域仍因證據不足保持未知；不能用陰影判異材。

模型、材質與必要重建程式沿用完成候選；現行視角由同一新版模型重繪後轉為 WebP，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

本次只公開模型、必要重建輸入／腳本、預覽與說明；完整來源、比較及研究審核不隨本批交付。根目錄PUBLIC-MODEL-SHA256SUMS僅校驗所列當前產品，舊表不驗證新版。重建ZIP只含必要重建檔與本說明；歷史來源及QA連結指儲存庫既有文件，非ZIP內的新增審核附件。
