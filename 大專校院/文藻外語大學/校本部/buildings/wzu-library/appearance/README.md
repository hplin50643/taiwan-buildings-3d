# 文藻圖書館大樓：正面八材質外觀交換版

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面，可見正面配色與中性側牆" width="240">](previews/front.webp)<br>正面，可見正面配色與中性側牆 | [<img src="display/rear-640.webp" alt="背面，僅外簷邊緣依同構件推估米白" width="240">](previews/rear.webp)<br>背面，僅外簷邊緣依同構件推估米白 | [<img src="display/top-640.webp" alt="頂視，屋面仍維持中性" width="240">](previews/top.webp)<br>頂視，屋面仍維持中性 |
| [<img src="display/elevation-640.webp" alt="正立面，可見帶窗與柱廊" width="240">](previews/elevation.webp)<br>正立面，可見帶窗與柱廊 |  |  |

點縮圖可開無失真原尺寸 WebP。[現行圖片校驗](display/preview-proof.json)。

## 本次屋簷左右與後緣米白延伸（推估）

將原屋簷兩側與兩段後緣共 4 個完整矩形／8 個原中性三角，延續原前緣米白材 3。原 5,236 著色面及逐面角色理由完全保留，其餘 6,890 面不變。原 6,898 面／3,379 點、原 first-seen 頂點順序、STL 位元、座標、面序及八色身份不變；現在中性 1,654、磚 348、青綠窗 184、淺石 3,351、灰梃 1,112、暗下窗 58、暗牌背 2、底座 189。新增逐面 `face_reasons` 方便審核，原角色計數仍保留對照。

範圍限 z=100…102 mm 的左右 x=±70.5、後 y=39 原外側面，四組面積 140、140、227、7.5 mm²。**後右段只能 x=66.75…70.5，不能誤取 x=65 起**：原服務塔窗洞切割 x=63.25…66.75 已切入屋簷，該缺口保持，不補幾何、不染其內回面。服務塔、屋頂、陰暗簷底、前磚牆與窗皆不改。

本輪親看校方圖書館正面照片，既有前屋簷米白可作同構件族的代理色；左右後緣是有界延伸推論，不宣稱背面每點有照片或真實材料接縫／色值量測，也不把前磚色套到整片側後牆。原照片與形體資料的時間限制照留，不作 2026 現況或實印保證；原屋頂與窗洞交接簡化不藉配色修正。照片只作私人研究，不入公開包。

新版 QA 在 `qa-continuous-walls/`，歷史 QA 與根 `SHA256SUMS` 原樣保留；根舊清單的 README 與外觀產物雜湊屬歷史版本，現行完整校驗以 `PUBLIC-MODEL-SHA256SUMS` 為準。原分類器是單面函式、外讀 palette，故保留其封裝與頂點序而非改套其他模型分類器。外觀重建 `python appearance/source/build_continuous_walls.py`；交換驗證 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景驗證 `blender -b --python appearance/source/verify_continuous_scene.py`。新增 ZIP 含原 STL、建模程式、八色色表及選取域，不含照片；不重算歷史製造檢核。

## 前版說明與保留限制

依校方正面實照，將原來全棟暖石色補為紅磚橫帶、青綠窗帶、米白柱廊與檐口、灰窗框及較深的下層玻璃／招牌背板。**3,379 頂點、6,898 三角面沿用原 STL，座標及面序完全不變；八個可編輯材質身份，不限制四色。** 文藻仍為既有 17 包，不增加校數或包數。

## 下載與編輯

- [通用表面色 3MF](wzu-appearance.3mf)：單一原網格、毫米單位。
- [可編輯 Blender scene](scene.blend)、[八材質調色表](palette.json)、[逐面材質與角色](face-materials.json)。
- [原 STL](../model.stl) SHA256：46fd8857dab8dadca6bc429ef697d4dbfe4a797c0b541347d331480a664c0a3c。

這是表面材質交換，沒有將色區分割為封閉實體，沒有噴頭映射、機器設定或 G-code。不同軟體未必將顯示色直接轉為多材料列印；GUI 匯入未驗證。玻璃用不透明近似色代理反射與遮蔭，不代表測得的材料色、透明度或透射率。

## 來源、方位與配色界線

本次完整實看[校方建築物介紹](https://c005.wzu.edu.tw/category/132558)所連結的[圖書館正面照片](https://c005.wzu.edu.tw/ezcatfiles/c005/img/img/716/L.jpg)。館名、四道上段帶窗、中央框及下段柱廊可對應既有模型。另一張 L-1.jpg 是同一角度的低解析版本，不算第二視角。照片拍攝日期未標示，不能據此聲稱 2026 年現況。

- 模型正面是 **y−**，只是模型座標，不是地理方位。紅磚色僅賦予現有正面 y = −28.5 mm 的平面；側後面未環繞套用磚色。
- 四道青綠窗帶僅用現有退縮窗背面 y = −27.2 mm，灰框只對應原加厚窗框；沒有把實際開口塗滿或增加玻璃／磚縫幾何。
- 可辨正面柱廊、陽臺梁柱、檐口與招牌框用米白近似。可見柱子的完整圓周與十字架整個構件採同一材質，是保守外推，不代表看過其每一面。
- 下層和檐下玻璃在照片中較暗，採深灰綠外觀代理；日照、反射與陰影不被斷言為不同塗料。中央招牌採深背板，**維持原模型省略文字**，不補金字或貼圖。
- 屋頂上表面、側後立面及未分類面保留中性。原來源另有斜角照片用於原始量體，本次未重新檢視該完整照片，不將原幾何來源誤算為本次背面配色證據。
- 既有前階僅採保守淺石色；模型底座是展示色，不作照片草地／廣場色。前庭地下採光罩、草坪、鄰棟與其他景觀仍依原範圍省略。

所有色值都是未校色照片的視覺近似，不是建材色票。原始照片、PDF 及私人對照不隨包公開；出處、檔案雜湊及用途見[來源覆核](qa/source-appearance-review.json)。

## 原幾何與製造限制

含底座尺寸仍為 150 × 91 × 115.10 mm，獨立縮尺、照片推估；側後服務塔深度及後窗序的原近似不因配色而提高精度。[原模型說明](../README.md)、[原網格驗證](../validation.json)、[原 576 個 0.2 mm 輪廓檢查](../contour-validity-check.json)與[原 116 個 1.0 mm 薄特徵抽樣](../thin-feature-check.json)完整保留。

原薄篩仍有 **8 個警示層，最大開運算面積損失約 4.264%**，涉及十字架細節／角點；本次沒有重跑或消除這些歷史警示。柱廊、屋簷、雨遮與挑空仍需檢查支撐、橋接及可拆性。未經新的 FFF 切片或實體試印，不能保證免支撐。

## 本次交換與場景檢查

[3MF 驗證](qa/exchange-validation.json)、[scene 重開驗證](qa/scene-validation.json)、[前版四圖歷史紀錄](qa/render-manifest.json)。XML／lib3mf 嚴格讀入逐面對比原 STL float32 座標及面序；零警告，單一材質改色往返保留其餘色及面指派。SDK 測試寫出最大量化差約 0.00000381470 mm、零退化面；測試改色檔不交付，交付 3MF 與原 STL 完全一致。

標準 Python 執行 source/build_appearance.py，由原 STL 與 palette.json 重建 3MF／逐面清單。Blender 4.3.2 執行 source/render_appearance.py 生成四圖與 scene，再執行 source/verify_scene.py；source/verify_exchange.py 使用 numpy/lib3mf 執行獨立對照、單材質編輯及位元一致的交換檔重建。這些是新增的外觀交換 QA，不取代原製造檢查。

## 驗證現行發布圖與原始渲染

用 `python3 verify_display.py` 檢查模型及 WebP（需 Pillow）。將模型複製到獨立工作目錄後執行完整 Blender 重繪，再從發布目錄執行 `python3 verify_display.py --replay <重繪的 appearance 目錄>`。重繪只在暫存生成 PNG，核對原 PNG 雜湊及解碼 RGBA；不把中間檔放回發布目錄。

[本版原 PNG 渲染紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/8185bfc41b95ea42ccdf0b6aede370b5494cd632/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-library/appearance/qa-continuous-walls/render-manifest.json)與[原目視紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/8185bfc41b95ea42ccdf0b6aede370b5494cd632/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-library/appearance/qa-continuous-walls/visual-review.json)為歷史快照，保留當時 PNG 雜湊。
