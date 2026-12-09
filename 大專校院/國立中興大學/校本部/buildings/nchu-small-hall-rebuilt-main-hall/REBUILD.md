# 重建

Python 3.12，套件版本見 requirements.txt。

    python build_model.py
    python validate_model.py
    blender -b -t 4 --python render_model.py -- --out /absolute/path/to/package

build_model.py 產生幾何、STL、彩色3MF與構件資料。validate_model.py 檢查拓撲及格式一致性。render_model.py 使用實際輸出網格渲染，並將原始構件保留在 Blender 隱藏集合。隱藏構件允許原始建模重疊，不是正式列印輸出。

座標以正面朝負Y，並非實測方位。每個名義單位轉為5毫米模型尺寸，不代表真實建築比例尺。未試印。

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/385bef61eccbcda962cdfaf8b1359c681373e3d5/大專校院/國立中興大學/校本部/buildings/nchu-small-hall-rebuilt-main-hall)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。
