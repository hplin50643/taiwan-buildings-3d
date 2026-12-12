# 可重現重建

Python3.12、requirements.txt及Blender4.3.2。

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build_model.py
.venv/bin/python validate_model.py
blender -b -t 4 --python render_model.py
blender -b scene.blend -t 4 --python verify_scene.py
```

不下載或依賴原圖／PDF／憑證。最後融合網格同時輸出STL、3MF、NPZ；場景只有一個可見成品網格，所有隱藏編輯構件逐件附證據。顯示編輯構件時有預期重疊，不應拿未融合構件直接當已驗證成品。

固定渲染種子、ZIP時間；PNG helper僅剝除文字／時間／EXIFmetadata，不改影像像素。Blender原生檔可有存檔環境差異，重建對照幾何及影像。簡化容差約0.00167mm，未以刪除不連通零件湊合驗證。


## 核對現行無損預覽

原生重建仍暫存 PNG 供逐位元組和中繼資料校驗。模型頁的固定歷史快照可下載原 PNG。現行 WebP 保存 1800×950 尺寸與每一像素，不是 PNG 編碼。

先依上方指定版本建隔離環境，另安裝 Pillow 12.3.0，再執行：

```bash
python verify_office_full.py --strict-retired --static-only
python verify_office_full.py --strict-retired --blender blender
```

第一行只檢查交付圖檔及其校驗證據，不啟動 Blender。第二行在暫存目錄完整重建及渲染，核對模型、原 PNG 與現行 WebP，另重開交付的 Blender 並核對正面渲染，不更改交付檔案。既有 QA 為歷史結果。未試印；驗證不代表建築現勘、實體列印或結構認證。
