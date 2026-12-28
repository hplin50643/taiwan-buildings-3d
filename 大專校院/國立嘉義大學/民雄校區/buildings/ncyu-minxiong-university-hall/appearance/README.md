# 嘉大民雄大學館：限域外觀配色

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="../display/front-current-640.webp" alt="正面斜視" width="240">](../display/front-current.webp)<br>正面斜視 | [<img src="../display/rear-current-640.webp" alt="背面斜視" width="240">](../display/rear-current.webp)<br>背面斜視 | [<img src="../display/elevation-current-640.webp" alt="正立面" width="240">](../display/elevation-current.webp)<br>正立面 |
| [<img src="../display/side-current-640.webp" alt="側面" width="240">](../display/side-current.webp)<br>側面 | [<img src="../display/top-current-640.webp" alt="頂視" width="240">](../display/top-current.webp)<br>頂視 |   |

新增外觀研究，不改原 STL 的2536個完整三角、座標或面序，不改歷史幾何/QA；不是新增一套建物。原版主館露出的白色前牆8面、前廳紅磚簷帶38面配色，其餘2490面中性；現版另含入口白框8面，見下方修正範圍。原單色預覽不作材料證據。

## 範圍與限制
- 主館白前牆：y=0、x[-6.25,43.75]、z[29.8,50.1]mm，8面、1014.99996mm²。包含同平面女兒牆，僅垂直前面。
- 前廳紅磚：三條原立面邊線 (47.875,-4.75)→(47.875,-21.375)→(32.25,-38.375)→(11.875,-38.375)，z[18.2,22.9]mm，38面、271.79717mm²。
- 每三角**所有頂點**必須位於精確平面及有限域，容差0.0002mm。理論三矩形面積與完整選面積相差約10.62507mm²，包含跨界原面拒選，以及沒有對應共面外表面的缺口；不能把此差額全部當成被拒跨界面積。不切面補色。這是粗化表面代理，不是逐磚貼圖。
- 玻璃、白門框、金字、採光錐頂、水平屋頂、側背及照片未證實部分均維持中性，不能將中性理解為實際灰色。簷頂薄深灰收邊未獨立建模，省略而不新增或將頂面塗紅。前方雕塑不在模型內。
- 兩官方照片支持前方兩角度。第一張三個EXIF日期皆2019-02-10 12:08:04；第二張無拍攝日期，不能套用第一張年份。原幾何含2011年街景，和2019/未定年配色跨年，**不是2026現況測繪**。色票是未校準視覺近似，不是色度測量或精確材質成分鑑定。

## 交付與重建
[可編輯3MF](ncyu-minxiong-university-hall-appearance.3mf)、[Blend](scene.blend)、[逐面材料](face-materials.json)、[色票](palette.json)、[來源](SOURCES.md)、[授權說明](LICENSE-NOTICE.md)、[可攜重建包](rebuild-source.zip)。

頂視依模型座標，不是地理北向圖。

將重建包解壓後於 appearance/source 安裝 requirements.txt，依序執行 build_appearance.py、verify_exchange.py、verify_material_boundaries.py；Blender 4.3.2以 `blender -b -t 2 -P appearance/source/render_appearance.py` 產生Blend與五圖，再同法執行 verify_scene.py。原STL在appearance上一層。固定環境下乾淨重建3MF/maps/五PNG逐bytes一致；Blend作幾何/材料/編輯語義驗證，不宣稱二進位一致。

3MF嚴格匯入與材質編輯另存重開、Blend材質編輯另存重開、完整面域及乾淨重建驗證見qa。未做實際切片/實體試印，不新增可印保證。多材料匯入與映射取決於切片器，請檢查單位及材料分配。

## 2026-11-13 有限外觀修正｜模型交付版
獨立入口白框外前環完整8面0→既有白1；2536面幾何/面序不變，其餘2528indices/原3材保持。現2482中性/16白/38磚。原旋轉解析平面完整shared-edge域，全三角外框扣門洞支承；不門內、玻璃、孔側、返面、頂底或紅簷。沿白族非同主牆材料認證；原10×12外框/7.1×8.6門洞/0.1底條、比例與遮擋段有界推估，未建電子牌/門框細節。2011/2019/未定年限制維持。
模型沿用完成候選的原 bytes；PNG 為歷史輸出，現行展示使用已校驗的 WebP；不改幾何、不增加分界、不稱全棟精確配色或實體試印通過。公開預覽只含模型，不含新增圖片文字。原來源年代、工程及列印限制仍適用。先前敘述與審核屬其原版本，本段僅更新上述局部範圍。
本次只交付模型、必要重建輸入/腳本、預覽與此說明；完整研究與獨立審核紀錄另行保留，不在本批公開。PUBLIC-MODEL-SHA256SUMS只核本次所列公開產品，舊校驗與QA不代表本次新版。

展示大圖為無損 WebP，與此版本模型依原鏡位重繪的 RGBA 一致；點縮圖可開啟原尺寸。原 PNG 可在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/dffb321fcd564f2b6ec13d1c4691e7a0a3fa0b00/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%98%89%E7%BE%A9%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E5%8D%80/buildings/ncyu-minxiong-university-hall/appearance/previews)查看；歷史證據保留當時紀錄，不作現版校驗。 現版以[公開檔案校驗](../PUBLIC-MODEL-SHA256SUMS)及[展示校驗](../display/SHA256SUMS)為準。
