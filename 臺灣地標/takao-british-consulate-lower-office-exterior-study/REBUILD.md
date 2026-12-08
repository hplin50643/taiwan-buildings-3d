# 重建

既有Python環境：trimesh5.2.0、manifold3d3.5.4、numpy；Blender4.3.2。

```sh
python build_model.py
python validate_model.py
blender -b -t 4 --python render_model.py
blender -b scene.blend --python verify_scene.py
```

建構先用100內部單位/m，輸出乘0.08，結果8mm/來源公尺。數值正規化不增加測繪精度。無網路下載依賴，來源影像不嵌入輸出。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
