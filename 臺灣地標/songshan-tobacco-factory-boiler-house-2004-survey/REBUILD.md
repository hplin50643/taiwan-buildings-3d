# 可重現重建

需要Python3.12、requirements.txt所列套件及Blender4.3.2或相容版本。

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install Pillow==13.0.0  # 驗證 WebP 預覽用
.venv/bin/python build_model.py
.venv/bin/python validate_model.py
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
.venv/bin/python verify_display.py --replay "$preview_dir"
blender -b "$preview_dir/scene.blend" -t 4 --python-exit-code 19 --python verify_scene.py
```

腳本只讀寫同資料夾，不下載、不需憑證或來源圖片。八圖直接渲染融合網格，3MF保留逐面色；STL不保留色彩。所有正構件先融合，再扣除標記subtract的缺門/孔洞/煙囪口刀模。作者盲孔深度及暗色內面不是完整室內。隱藏構件可編輯，顯示後會有預期重疊；唯一可見融合物件才等於最終網格。

簡化容差模型0.0025mm，未用刪除不連通構件方式湊合檢查。固定3MF ZIP時間與渲染種子；Blender檔可能含存檔環境差異，幾何和逐圖像素才是乾淨重建的等值檢查對象。

`render_model.py` 呼叫同包 `normalize_previews.py`，只剝除PNG文字／時間／EXIF附加欄位，不重壓影像或改變像素，避免公開主機路徑。

獨立構件查核：`.venv/bin/python review/check_model.py`。乾淨重建結果見 `REBUILD-QA.json`；STL、3MF、NPZ與兩份構件資料逐位元相同，八圖像素相同。

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
