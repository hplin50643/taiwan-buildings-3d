# 國立中央大學大禮堂｜有界配色與頂緣外弧

## 2026-11-17 同一道頂緣外弧連續補色（目前版）

原負y側58面已配灰白 `#CDCEC5`；本次沿同一連續頂緣外弧，為正y側58個原三角面補相同灰白，外弧共116面。這是**同構件連續材質推估**，不是新取得另一側實景或色彩校準證據。選面只在原144邊形外側平面、z83至84.8毫米範圍；內側、頂／底面、端面與整片主牆皆不擴色。

原STL、9,614面座標與面序完全保留；其餘9,556面材質不變。材質面數依序2262、1056、6028、152、116。[交換驗證](qa/continuous-rim-verification.json) · [29個外側平面獨立覆蓋檢查](qa/continuous-rim-support.json) · [本版來源](continuous-rim-source.zip)。彩色鋁板拼片仍缺幾何邊界，不整面亂塗。 [場景回讀](qa/continuous-rim-scene.json) · [重建一致性](qa/continuous-rim-rebuild.json) · [本版五視圖記錄](qa/continuous-rim-render-manifest.json) · [視覺檢查](qa/continuous-rim-visual-review.json)

重建：`python appearance/source/build_continuous_rim.py`，`blender -b -t 2 -P appearance/source/render_continuous_rim.py`。獨立支承面檢查另需Shapely。下方舊版範圍／QA為歷史記錄；本次不宣稱重做歷史層檢或實體列印。


同一既有模型的外觀附加層，不是新增棟數或整棟精準彩色。尺寸約150 × 118 × 84.8 mm，所有9,614個三角面完整沿用，原STL bytes與面序不變。不修改原歷史模型，不替換首頁代表圖。

[表面色3MF](ncu-auditorium-appearance.3mf) · [可編輯Blender](scene.blend) · [逐面指派](face-materials.json) · [色表](palette.json) · [來源](SOURCES.md)

## 有界配色與中性範圍
- 入口x正向的原橢圓直立前廳玻璃：暗灰藍不透明展示代理，不把夜間黃光、藍天或樹影固化成材料，不聲稱校準RGB或真玻璃透明。
- 原水平框與垂直支柱：銀灰色，僅選原浮雕完整三角面；水平框原範圍x≥-14，不向背後延伸。
- 明確獨立的前廳上表面z=46.8、x≥0：淡灰屋面；跨前後邊界的三角形保持中性。
- 上部彩色鋁板未建立拼片材料邊界，全部中性，沒有隨機棋盤染色；後高牆與下方彩板凸段混界保持中性，不整面塗白。底座、背側及其他未確認面中性。中性色不是實景色還原。
- 完整面平面成員檢查，不以三角面重心染色、不切面。模型窗格數與厚框為原有可印代理，並非精確實測。室內、機電、跨棟空橋、精細鋁板紋仍省略。

## 五個實際網格視角
[開啟 WebP 展示與本版校驗](../display/README.md)。縮圖可點開全尺寸無失真 WebP。現行校驗改用無損 WebP；[原補色渲染 PNG](https://github.com/hplin50643/taiwan-buildings-3d/tree/d9173faadc87d18195509ad69abbc43627666c18/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-auditorium/appearance/previews)可在固定版本回查，重建時仍可產生。

相機名稱不是地理方位。影像由同一交付3MF精確座標與逐面材質建立，不是AI效果圖。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![前廳斜視](../display/front-640.webp)](../display/front.webp)<br>前廳斜視 | [![後舞台斜視](../display/rear-640.webp)](../display/rear.webp)<br>後舞台斜視 | [![前廳立面](../display/elevation-640.webp)](../display/elevation.webp)<br>前廳立面 |
| [![側視](../display/side-640.webp)](../display/side.webp)<br>側視 | [![頂視](../display/top-640.webp)](../display/top.webp)<br>頂視 |  |

## 重建與驗證
Python依賴見source/requirements.txt，Blender 4.3.2。原model.stl須置於appearance上層，sha256為50964d7b2b33cb1489a01b8b3198e272d1a1a03c2d537dd9c7fb4030053e9d4b。

```
python appearance/source/build_appearance.py
python appearance/source/verify_exchange.py
blender -b -t 2 --python-exit-code 1 -P appearance/source/render_appearance.py
blender -b -t 2 --python-exit-code 1 -P appearance/source/verify_scene.py
```

交換QA驗證有向水密、單連通、頂點鏈單環、正體積、無重複/退化面、全部材質範圍合法、原座標/面序完全一致。lib3mf嚴格讀取零警告，實際單材質edit-save-reopen保持其他材質及面指派；SDK六位小數回存誤差單獨列示，不把該暫存檔交付。Blender同樣執行實編回存重開，無外部資產/嵌入腳本。

## 原限制原樣保留
原資料詳見母包README及歷史QA；本次不重跑製造層檢、薄篩或物理試印。原0.2mm幾何截面共424層閉合/有效性檢查，薄篩是1mm間距0.8mm XY形態開運算，非全域壁厚保證。底座平放；後舞台凹口頂部、幕牆橫框及屋頂局部小簷口仍須切片檢查支撐。小窗框、曲面尖端與薄簷口可能不能完整列印。

3MF為單一網格表面色，不是各色封閉實體、切片專案、噴頭映射或G-code。FFF GUI、多材料路徑、支撐可移除性及實體列印未測，不保證可印或免支撐。照片年代不同，非完整2026現況。模型仍是公開外觀估計，非測繪、施工或BIM。

[交換QA](qa/exchange-validation.json) · [Blender實編回讀](qa/scene-validation.json) · [獨立重建](qa/rebuild-validation.json) · [材料邊界](qa/material-boundary-audit.json) · [渲染記錄](qa/render-manifest.json)

[逐檔雜湊](SHA256SUMS) · [權利說明](LICENSE-NOTICE.md)


## 2026-11-14 有限外觀修正（重新建置交付版）

# Bounded upper rim background approximation

Fresh reconstruction, not lost-build recovery. Only 58 original neutral triangles on the negative-y uppermost outer vertical crown use new material4 upper_outer_rim_gray_white_background_approximation #CDCEC5/.88. Original four shaders and other9556 face indices, STL and geometry/order remain unchanged.

Original 144gon outer ellipse61.5/41.5 clipped at x<=-20.5, z83..84.8 is a thick coarse proxy, not surveyed panels. Fine joints/layers are not modeled. Top, positive-y, inner/bottom, straight ends and full-height wall excluded. Aerial images0/1 establish the light crown separately from colored inner roof; ground3/4 only supplement family. Perspective endpoints and partial tree occlusion allow bounded same-component continuation, not calibrated color or material certification.

29 independent complete planar shared-edge BFS domains are checked against original facet rectangles with per-triangle containment and reverse coverage. Area109.74475487859851mm², nonzero float32 outside0.0002169189541676994mm² and reverse missing0.00003119305987776717mm²; per-facet tolerance .001mm². Historical QA/root README/OBJ retained, not current verification. Install source/requirements-current.txt, run build_current.py then verify_current.py, Blender render_current.py. Five original1200² CPU48 cameras preserved. Original engineering/print limits remain; no print certification.

# Public reference links

- https://oss.gooood.cn/uploads/2021/11/009-multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.jpg
- https://oss.gooood.cn/uploads/2021/11/010-multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.jpg
- https://oss.gooood.cn/uploads/2021/11/014-multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.jpg
- https://oss.gooood.cn/uploads/2021/11/015-multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.jpg
- https://oss.gooood.cn/uploads/2021/11/016-multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.jpg
- https://www.gooood.cn/multi-functional-auditorium-national-central-university-by-jjp-architects-and-planners.htm

Architect-supplied photographs; aerial0/1 primary, ground3/4 supplemental, evening2 not rim color evidence. EXIF subIFD self-reports2020 capture dates, no offset and not authenticated. IFD0 2021 dates are modification fields, not capture. No private images or hashes redistributed.

現版共 5 個顯示材質（含未知中性色）。上方原材質數、面域與QA描述為歷史版本，僅由本節有限範圍更新。本版是重新建置，不是尋回遺失草稿；不新增幾何或擴充補色範圍。

本節提及原ZIP/QA/校驗數目屬歷史記錄，不是現版ZIP清單。現版ZIP僅含原STL、必要舊建置與渲染程式、三支現版包裝／驗證程式、requirements-current.txt與本README及授權說明（如原有）。完整來源研究、照片、私人審核與廣泛校驗清單不公開。PUBLIC-MODEL-SHA256SUMS僅核當前交付產品；原QA不替代當前驗證。

現版命令：`python -B appearance/source/build_current.py`、`python -B appearance/source/verify_current.py`、`blender -b -t 4 --python-exit-code 1 --python appearance/source/render_current.py`。依requirements-current.txt安裝必要依賴。直接執行舊builder會重建歷史配色。包裝程式僅執行固定本地舊程式，新增材質時只替換新材質粗糙度運算；寫模型、材質、場景、原視角PNG與當前本地QA。歷史報告先保存再還原；原不存在時只刪該次產生的舊名報告。不進行網路或憑證操作。
