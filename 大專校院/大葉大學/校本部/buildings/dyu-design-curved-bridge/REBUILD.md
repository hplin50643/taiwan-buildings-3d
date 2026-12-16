# 可重建流程

Python 3 + requirements.txt（numpy、trimesh、manifold3d、Pillow），Blender 4.3.2（現行預覽使用的版本）。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b -t 4 --python-exit-code 1 --python verify_scene.py
work=$(mktemp -d)
cp mesh-data.npz editable-parts.json construction-parts.json render-manifest.json "$work/"
blender -b -t 4 --python-exit-code 1 --python render_model.py -- --out "$work"
python verify_preview_pixels.py --render-dir "$work"
```

`build_model.py` 不需外部照片或網路，先建立可編輯構件，再實體聯集並保留面材質。`mesh-data.npz` 為 STL/3MF/Blender/render 的同一網格基準。六圖由此網格生成；各圖旁 render.json 綁定網格及腳本 hash。重建 QA 在新暫存目錄執行程式，比對頂點、面、材質陣列與 STL hash。3MF ZIP 容器時間可不同，不作無意義的整 ZIP 位元判準。

既有材質與構圖不變。重繪原生 PNG 只放暫存，不提交。[現行像素清單](PREVIEW-PIXELS.json)核對解碼 RGBA；如另取得[歷史 PNG](https://github.com/hplin50643/taiwan-buildings-3d/tree/d402b006e74f0758866e93dff1c003e46e08a845/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%A4%A7%E8%91%89%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/dyu-design-curved-bridge)，可選加 `--archive-dir 歷史模型目錄`。原先的 `verify_render_bindings.py` 僅供[舊版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/d6ad5974a1bb2bf491a8f16771aea41373717188/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%A4%A7%E8%91%89%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/dyu-design-curved-bridge)驗證原 PNG，保留原程式以維持舊校驗證據。
