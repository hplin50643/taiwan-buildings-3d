# QA範圍
- validate_model.py：獨立讀回STL與3MF，檢查封閉、單連通、正體積、有限頂點、非退化三角形、每邊二面以及頂點/面/材質/毫米單位一致。
- verify_scene.py：實際重開BLEND，逐頂點/面比對，單個可見統一網格、隱藏可編輯件、無外連圖片、無內嵌程式文字。
- 真實Cycles渲染六視角；主視圖yaw36.87°、elevation23.43°，其餘視圖另列render-manifest.json；不把未渲染圖片當已檢查。
- 獨立視覺比對結果見visual-review.json；幾何QA不等於照片相似度或可印認證。
- 估計、未知背立面、年代與未試印限制見README與parameters-evidence.json。

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/0998427dd992f70cc0a3714aa471a76f405f6627/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E5%A4%A7%E5%AD%B8/%E5%BA%9C%E5%9F%8E%E6%A0%A1%E5%8D%80/buildings/nutn-gezhi-courtyard)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。
