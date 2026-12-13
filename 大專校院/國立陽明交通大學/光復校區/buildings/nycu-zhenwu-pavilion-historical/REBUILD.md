# 重建

使用 requirements.txt 的 Python 套件，執行：
```
python -m pip install -r requirements.txt
python validate_model.py
python verify_rebuild.py
blender -b -t 4 --python verify_scene.py
python verify_render_bindings.py --rebuild
```
完全不需下載或嵌入來源照片。verify_rebuild 在新暫存目錄獨立重建，逐項核 vertices/faces/materials 與 STL SHA256；若要修改參數重新輸出模型，請先複製套件，再在副本中執行 `python build_model.py`。不要用重包裝的 3MF 覆蓋發布檔：幾何與材質可一致，但壓縮檔時間欄位可能不同。現行校驗核對原尺寸 WebP 檔案 SHA-256、解碼 RGBA SHA-256、尺寸及原有相機與網格綁定。加上 `--rebuild` 時，原渲染器在獨立暫存目錄產生六張 Blender PNG，逐張比對解碼像素；不會改寫發布圖片、原始綁定或場景。不帶參數時只核對目前檔案。歷史 PNG 與位元組校驗見 [固定版本紀錄](display/lossless-proof.json)。
