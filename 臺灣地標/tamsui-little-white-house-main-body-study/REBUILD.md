# 重建

Python 3 + requirements.txt；Blender 4.3.2。只在複製的新目錄運行，勿覆蓋凍結包。

```sh
python build_model.py
python validate_model.py
blender -b -t 4 --python render_model.py -- --out "$PWD"
blender -b scene.blend --python verify_scene.py -- --out "$PWD"
```

Blender保存交付合併網格及隱藏的可編輯構件集合。隱藏構件尚有設計重疊，不能直接當成最終可列印網格；STL/3MF才是一體合併版本。無外部貼圖。


### 獨立校驗目前的展示圖

```bash
preview_dir="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$preview_dir/"
blender -b -t 4 --python-exit-code 19 -P render_model.py -- --out "$preview_dir"
python verify_display.py --replay "$preview_dir"
```

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
