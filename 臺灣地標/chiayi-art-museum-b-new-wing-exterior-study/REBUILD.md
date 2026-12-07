# 重建

使用 requirements.txt 所列 Python 套件執行 `python build_model.py`、`python validate_model.py`。使用 Blender 4.3.2 執行 `blender -b --python render_model.py -- --out /absolute/output`，再 `blender -b scene.blend --python verify_scene.py -- --out /absolute/output`。來源原圖不是重建依賴。

所有尺寸與省略限制見 README；重建相同不等於建築實測正確。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
