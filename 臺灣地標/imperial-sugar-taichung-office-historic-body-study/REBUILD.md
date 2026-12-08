# 重建

以 requirements.txt 環境執行 `python build_model.py`；`python validate_model.py` 檢查網格／格式；Blender 4.3.2 執行 `blender -b --python render_model.py` 重建原始構件場景與六視圖。請在複本目錄重建，以免覆蓋已審核檔案。來源原圖無須嵌入。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
