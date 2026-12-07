# 重建

在含 numpy、trimesh、manifold3d 的 Python 環境執行 `python build_model.py`，再執行 `python validate_model.py`。以 Blender 4.3.2 執行 `blender -b --python render_model.py`，再以 `blender -b scene.blend --python verify_scene.py` 重開驗證。版本記錄見 requirements.txt。重建會改寫本資料夾輸出，請在副本執行。前次 Blend 備份 .blend1 不屬發布包。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
