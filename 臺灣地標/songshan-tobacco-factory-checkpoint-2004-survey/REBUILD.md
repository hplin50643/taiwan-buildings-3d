# 可重現重建

Python3.12、requirements.txt及Blender4.3.2。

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

腳本不連線、不需來源PDF、圖片或憑證。單一可見融合網格是匯出成品；隱藏編輯構件包含預期重疊與逐件來源證據。所有圖由同一最終網格渲染，沒有貼入照片。3MF逐面色；STL無色。

固定隨機種子及ZIP時間，PNG helper只移除文字／時間／EXIFmetadata，不改像素或重壓IDAT。Blender原生檔可能有環境差異，重建比較幾何和逐圖像素。簡化容差0.01mm，未任意刪除斷開構件。

獨立驗證可執行 `.venv/bin/python review/check_model.py`，只依requirements套件，不需scipy或networkx。獨立source gate見 `review/source-preflight.json`。

乾淨重建結果見REBUILD-QA.json：STL/3MF/NPZ/兩份構件JSON與八張PNG逐位元相同，兩邊場景重開核對均通過。

現行交付的 SHA-256 與圖片格式可另用 `sha256sum -c SHA256SUMS` 或 `python verify_display.py` 校驗（Python 需 Pillow）。獨立渲染只在暫存資料夾產生 PNG，以解碼後 RGBA 與已發布無失真 WebP 比較，不改現行圖片。舊版 PNG 與校驗連結見 README。
