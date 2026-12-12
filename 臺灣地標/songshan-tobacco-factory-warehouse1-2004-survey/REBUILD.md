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

## 現行無損 WebP 檢核

原本的建模、場景與 PNG 算圖流程不變。完整檢查請使用安裝了上列 Python 套件及 Pillow 的環境，執行：

```bash
python verify_warehouse1_full.py --out . --blender blender
```

檢查程式使用暫存目錄重建九張 PNG，逐張對照原簽章及現行無損 WebP 的像素。另重開已交付的 Blender 場景並重新產生正面圖；原生場景的 PNG 輸出路徑不變。原 PNG、工具和既有資料可在[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/f8e1dbe99efe279d405be5fe603adc1468d409ff/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/songshan-tobacco-factory-warehouse1-2004-survey/)查閱。發布處理狀態的原欄位屬歷史包裝資料，本次無損轉換不更改它或授權聲明。
