# 驗證範圍

檔案幾何核驗見 QA.json；Blender重開見 BLEND-QA.json；限定外觀審核見 visual-review.json。不得將其視為試印、精確現況、法規或最小壁厚認證。

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/a10e6f05c789c07508878873e6eb4c718e7fb27a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-general1-main-wing)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。
