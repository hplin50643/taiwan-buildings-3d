# 義守大學學生活動中心：原面有限磚材外觀層

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="入口正面" width="240">](previews/front.webp)<br>入口正面 | [<img src="display/left-640.webp" alt="花園側" width="240">](previews/left.webp)<br>花園側 | [<img src="display/right-640.webp" alt="東側" width="240">](previews/right.webp)<br>東側 |
| [<img src="display/rear-640.webp" alt="背面" width="240">](previews/rear.webp)<br>背面 | [<img src="display/top-640.webp" alt="俯視" width="240">](previews/top.webp)<br>俯視 |  |

可點縮圖開啟無失真大圖。[現行重繪與像素校驗](display/preview-proof.json)。

## 本次東池側上兩條磚帶同族延色

在原入口／花園側 238 個磚面之外，將東池側 +X 上兩條原磚帶共 164 個原中性三角（82＋82）延續低彩度不透明磚色材 1；既有 238 著色面與全部未變更理由保留。現在磚面共 402、中性 9,224，其餘 9,462 面不變；原 9,626 面／4,775 點、兩色表、STL bytes、座標與面序不變。

候選僅 x=58.32 mm 朝 +X 的有限原外牆，y=−40.905…40.905 mm；兩帶原三角實際 z 範圍為 30.215…40.475、41.555…51.66 mm，完整原面相加約 683.437445／670.756853 mm²，與已著色西側對應域面積相同。窗洞、窗框及回邊、白色水平帶、下牆柱、屋頂、入口山牆與門廊全部排除，不切面或增面。**南背面因原模型未建立可靠窗列，仍 HOLD，不把整片背牆染磚。**

本輪親看校史兩張官方 2022 caption 照，以及總務處官方場地照片 PPT 第 9 頁「戶外劇場(學校泳池旁)」嵌圖。後者在劇場左後方顯示東池側上部紅磚與白帶，但劇場遮住部分，攝影年代不明；完整兩帶仍含有界同磚族延伸推論，不宣稱每點皆有照片或精確校色。2022 為校方caption年，不是認證拍攝日，所有來源不作 2026 現況保證。原四坡／窗列／尺度及歷史來源限制不變；未實體試印，照片與PPT僅私人研究，不入公開包。

新版 QA 在 `qa-continuous-walls/`；歷史 QA、`source-manifest.json` 及 `SHA256SUMS.txt` 原樣保留作歷史記錄，舊檔案雜湊不代表本次產品。新版使用 `appearance/SHA256SUMS` 與根 `PUBLIC-MODEL-SHA256SUMS`。重建 `python appearance/source/build_continuous_walls.py`；交換驗證 `python appearance/source/verify_continuous_exchange.py`；渲染 `blender -b --python appearance/source/render_continuous_walls.py`；場景驗證 `blender -b --python appearance/source/verify_continuous_scene.py`。ZIP 含原 STL、建模程式、原選取域與新增東帶域，不含照片。原兩材質的中性並非實景灰材質，維持原權利聲明。

## 前版基線（不是現行配色總數）

既有模型的有限外觀改善，不是新增建築或全棟實景精準復原。只將+Y入口與−X花園側上兩帶的238個完整原磚面染為低彩度暖紅褐不透明代理色，合計2900.7799204075227 mm²；其餘9388面保持中性。兩組入口33／41面、兩組花園82／82面。沒有量測實景RGB、反射或材質厚度。

## 現行檔案與重建

- [彩色3MF](isu-student-activity-center-appearance.3mf)：單網格、全部原頂點、兩個可獨立改色材質。
- [Blender原生可編輯檔](scene.blend)：全部原面；材質與頂點實際修改／保存／重開驗證。
- [入口正面](previews/front.webp)・[花園側](previews/left.webp)・[東側](previews/right.webp)・[背面](previews/rear.webp)・[俯視](previews/top.webp)
- [現行重建原始碼 ZIP](rebuild-source.zip)：在暫存副本解壓後，依本頁上方四支現行腳本操作。前版腳本不能用來核對現行東池側配色。依賴為 NumPy、lib3mf 2.5.0、Blender 4.3.2。

## 現行配色界線

入口、花園側與東池側上兩帶只選完整既有三角面，三頂點與外法向都要符合範圍。東池側其他區域、整個南背面、窗框及凹窗回邊、白色橫帶、下牆與柱、入口山牆及門廊、屋頂、底座均未補色。未染區的中性材質不代表現場顏色；不新增貼圖、切面或幾何，色界也不等於真實接縫。

## 幾何、可編輯性與歷史QA
原STL bytes不變：9626三角面／4775頂點，150×145×66.55000305 mm。原面順序、三頂點、有向繞序、單位、底座與簡化保留；完整原34件另存私有完整備份，包括原QA／原預覽／原生檔。交付STL／3MF座標精確，SDK另存的隔離編輯測試副本有float32微量化（精確值見qa），不把它宣稱原位元完全不變。

原strict數位QA歷史pass：333層／2698多邊形，最大單元opening損失0.9668832297%、全層0.1092317211%；9626×4=38504有限表面樣本最短首段實心弦0.8099994659 mm，140屋頂樣本最小1.2053391 mm。4大入口柱、17細柱、2後支柱與12側壁柱根部連接。這些不是全表面任意方向最小厚度保證，本次不重跑歷史製造檢核，沒有實際切片路徑或實印保證；保留支撐評估，不建議任意縮小。

原README的2022正西／2024屋頂／2009泳池側混合年代、官方1988／1989和2563／2569 m²差異、南窗列未知、名目附屬／底座高度、照片推估高度與平面、四坡屋頂及凸板列印簡化等全部保留。本次只改善外觀，不解決既有幾何不確定性。

## 來源與權利
見 [SOURCES.md](SOURCES.md) 和 [LICENSE-NOTICE.md](LICENSE-NOTICE.md)。照片僅私下觀察，不附圖像、照片像素、貼圖或藝術品。2022是官方caption年而非EXIF攝年，不推論2026現況。技術完成不等於第三方權利清除或法律適用保證。

請在暫存副本從模型根目錄以 Blender 4.3.2 執行 `appearance/source/render_continuous_walls.py`，再用發布版的 `python appearance/verify_display.py --replay <暫存 appearance 目錄>`（需 Pillow）核對無失真 WebP 的 RGBA。現行 `appearance/source/verify_continuous_scene.py` 也以 WebP 像素驗證，不提交重繪的中間 PNG。 [遷移前說明與驗證紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/e988b6a65884f1febedc5ba391707ed53bb8573e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E7%BE%A9%E5%AE%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/isu-student-activity-center/appearance/README.md)。
