# QA 範圍

幾何及格式實跑結果見QA.json；Blender重開檢查見BLEND-QA.json；獨立來源/預覽比對見visual-review.json。

分開幾何通過與外觀有界近似：無現地測量、無實體試印、無全域最薄壁保證。兩盞細燈需切片/支撐/韌性評估。交錯屏牆位置由四照片核對，尺寸與鋪面仍估計。

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/0170732cde1c1a2728002985b3afd986d396ec79/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-east-gate-core)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。
