# 檢查及限制

## 原始 STL 拓樸
原始二進位 STL 僅完全相等座標焊接記帳，不修法線、不補洞、不移除小面：110848 面，54298 點，連通殼 1；退化面 0、重複面 0、異常邊 0、頂點鏈失敗 0。尺寸 244.00 × 196.00 × 97.73 mm。生成階段布林、幾何簡化及 float32 構造回讀去除量化零長邊是建模流程，原始輸出 QA 不修補。

## 薄截面、局部、懸垂：保留失敗
0.2 mm 全域層距加最高點下0.001 mm，共 489 層；119 層未通過 0.8 mm 截面侵蝕篩檢；輪廓有效性 True。沒有尖端豁免。8 個局部區域、29 平面，5 平面有薄截面失敗。空開口的空截面不當厚度通過。詳見 qa-layers.json 與 qa/local-features.json。

z>3.01 mm，向下超45°面 12534，面積 16007.93 mm²。只是表面啟發式，不是支撐／切片模擬。0.9 mm 膜、細竹帶、椅面和彎肋可能需支撐或加厚。**未實際列印、試裝、載重；不保證免支撐或直接可印。**

## 可重現驗證
最終驗證紀錄在 qa/：lib3mf 嚴格讀取、單材質修改保存重開；Blender 同網格／材質讀回及修改保存重開；前視重新渲染；獨立目錄由程式重建模型與五張圖。執行 Blender 使用 --python-exit-code 1；現行原尺寸無損 WebP 驗證檔案 SHA-256、解碼 RGBA、尺寸，並核對現存場景、網格、相機與原始 manifest。歷史 PNG 位元組雜湊仍保留，見 [現行與歷史對照](qa/preview-webp.json)。此環境 Blender 不支援 OpenImageDenoise，使用固定種子 CPU Cycles、64 samples、無降噪；影像雜訊不是幾何缺陷。

STL 與3MF各三角形一致。顏色以原始布林表面候選48面的最近點距離轉移到簡化網格，微小交界色面為近似；Blender 的膜半透明 shader 不是實物材料量測。藍色展示底板不代表現地鋼基梁。來源審查只涵蓋觀察近似，不是工程認證。

核對發布套件：安裝 requirements.txt，執行 `python verify_package.py`。
- `python preview_pixels.py --rebuild`：用 Blender 4.3.2 從同一已簽章模型和原渲染器，在獨立暫存目錄產生五張 PNG，比對解碼像素與原始相機／取景。
- `blender -b -t 4 --python-exit-code 1 --python verify_render.py`：重開原始發布場景，重繪前視並核對解碼像素；不改寫任何已發布檔案。若 Python 不在預設環境，可令 MODEL_VERIFY_PYTHON 指向有 Pillow 的 Python。
- 修改參數或驗證生成／交換流程時，請以套件副本執行 build_model.py、qa_model.py、check_features.py、verify_scene.py、verify_exchange.py，且 QA 必須對應該次實際模型。原始 renderer 的 PNG 是暫存重建輸出，請勿覆蓋現行發布套件。
