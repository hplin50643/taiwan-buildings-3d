# 重建
Python3＋numpy、trimesh、manifold3d執行 `python build_model.py`，再 `python validate_model.py`。Blender4.3.2：`blender -b -t 4 --python render_model.py`；重開scene後跑verify_scene.py檢全部evidence。原PDF與照片非重建依賴。輸出毫米，名義1:100；需有相同套件環境，不在腳本自動安裝。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
