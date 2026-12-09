# 驗證範圍

QA.json：有限頂點、非零面、封閉/一致繞序/正體積、單一連通、每邊兩面、STL與3MF頂點/三角面/材質一致、mm單位。
BLEND-QA.json：實際BLEND可見網格與NPZ吻合、隱藏可編輯構件、無外部照片/字型。
visual-review.json：獨立模型/官方圖像與平面核對，包含限制，不以幾何通過推定真實建築精確或可列印。
尚未對GitHub進行寫入；遠端讀回、commit連結、磁碟與RAM量測必須由發布者另完成。

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/874874b0f4d3edebd8b73c2cbe2104d2ea115688/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E5%A4%A7%E5%AD%B8/%E5%BA%9C%E5%9F%8E%E6%A0%A1%E5%8D%80/buildings/nutn-wenhui-courtyard)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。
