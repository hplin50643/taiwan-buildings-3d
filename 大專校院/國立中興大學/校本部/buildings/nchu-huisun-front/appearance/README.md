# 國立中興大學惠蓀堂西向前棟段：正面磁磚與上排玻璃限域外觀代理

[彩色3MF](nchu-huisun-front-appearance.3mf) · [可編輯Blend](scene.blend) · [面材質對照](face-materials.json) · [色盤](palette.json) · [來源](SOURCES.md) · [重建原始碼包](rebuild-source.zip)

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="../display/front-current-640.webp" alt="正面斜視" width="240">](../display/front-current.webp)<br>正面斜視 | [<img src="../display/rear-current-640.webp" alt="模型背視（局部截面）" width="240">](../display/rear-current.webp)<br>模型背視（局部截面） | [<img src="../display/elevation-current-640.webp" alt="正立面" width="240">](../display/elevation-current.webp)<br>正立面 |
| [<img src="../display/side-current-640.webp" alt="側面" width="240">](../display/side-current.webp)<br>側面 | [<img src="../display/top-current-640.webp" alt="頂視" width="240">](../display/top-current.webp)<br>頂視 |  |

現版 3,422 面包含正面磁磚 286 面、上排玻璃 2 面及中性 3,134 面。只建西向前棟段。

## 範圍與年代限制
這是1993年第二代惠蓀堂的**西向前棟段**，不是完整惠蓀堂；後方演藝廳、主廳屋頂、太陽能設備及後立面不包含。此次依官方完整實拍，只給既有平直主正面280完整三角指定乳白米灰磁磚近似 #C7C5B7、上排連續玻璃背平面2完整三角指定低飽和灰藍 #7C9198。不繪磁磚紋理、金字、雲影或倒影。其餘3140面中性 #AAA79F，不把中性當實際材色。

下排右端可見金屬防護格柵，原背板沒有與格柵分面，因此**下排及下層玻璃不整面染藍**。原前置窗梃、獨立凸框、窗洞側壁、圓角側背、屋面、人工後截面皆保持中性，沒有把正面證據推到未知朝向。

官方館訊2022.06 No.53〈必點！畢典〉圖說惠蓀堂（2018）攝影／蔡宗憲；E1-6、E1-9原JPEG的EXIF DateTimeOriginal、DateTimeDigitized及DateTime三欄均為2018-09-21（分別16:00:14、16:01:04）。照片未標時區，相機時鐘未獨立校準。**2022出版及2026-10-22研究不是拍攝日期**。原模型幾何依2021/2024照片，此次2018色彩依據跨年，不能宣稱同一時間狀態或2026現貌。色值為未校準目視近似，非精確測色或玻璃成分判定；玻璃用不透明實體表面代理。

原STL3422三角、1537頂點、150 × 64 × 約50.2 mm；原bytes、三角座標/繞序/面序不變，不切面、不新增面、不重拓撲。磁磚逐三頂點同時位於y=-14、x∈[-68.3,68.3]、z∈[26.5,49.3]；玻璃位於y=-12.25、x∈[-54,54]、z∈[41,45]；容差0.0002mm。不是中心點或bbox-only。磁磚1974.32024mm²、玻璃432mm²；[完整面邊界QA](qa/material-boundaries.json)。未做實際切片/試印，不承諾最小壁厚或免支撐，歷史製造QA未重算。各模型獨立縮放，不是等比例校園拼圖。

## 重建
Python安裝source/requirements.txt，同層上級放原model.stl。依序執行 python source/build_appearance.py、python source/verify_material_boundaries.py、python source/verify_exchange.py；再 blender -b -t 2 -P source/render_appearance.py 及 blender -b -t 2 -P source/verify_scene.py。交換strict零warning並真edit-save-reopen；Blend可編輯材質。乾淨第二目錄3MF/maps/palette/五PNG逐bytes一致，Blend語義一致，不宣稱二進位一致。

[交換QA](qa/exchange-validation.json) · [Blend QA](qa/scene-validation.json) · [獨立重建QA](qa/rebuild-validation.json) · [校驗碼](SHA256SUMS) · [權利說明](LICENSE-NOTICE.md)


## 2026-11-13 有限外觀修正｜模型交付版
兩上窗帶間的原中橫帶前完整6面0→既有磚族1；3422面幾何/順序不變，其餘3416面及3原材保持。磚286、玻璃2、中性3134。原帶扣牌板投影的全三角支承驗證，不切新界。原直帶超平牆末端到圓角是有界同帶代理推估，原牌板位置/比例與實照不同；不補字樣或磚縫，不延頂底側/窗梃/字板/下柱。2018來源與原2021/2024幾何跨年，不稱當前現況。
模型與原生視角圖沿用完成候選的原bytes；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

原彩色 PNG、舊校驗及重繪紀錄可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/7a0e66036ecc5a3cf45780ee73a25ddbf975de7e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E8%88%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nchu-huisun-front)追溯。現行大圖用[像素對照表](../display/archive-png.json)校驗：`python display/verify_webp.py`（需 Pillow）。若需重繪，在獨立目錄執行現行外觀渲染；用 `--replay-root /path/to/replay` 比對尺寸及解碼像素，不把中間 PNG 放回現行庫。
