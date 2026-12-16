# 可重建流程

Python 3 + requirements.txt（numpy、trimesh、manifold3d、Pillow），Blender 4.3.2（現行預覽所用版本）。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b -t 4 --python-exit-code 1 --python verify_scene.py
work=$(mktemp -d)
cp mesh-data.npz editable-parts.json construction-parts.json render-manifest.json "$work/"
blender -b -t 4 --python-exit-code 1 --python render_model.py -- --out "$work"
python verify_render_bindings.py --render-dir "$work"
```

`build_model.py` 不需外部照片或網路，先建立可編輯構件，再實體聯集並保留面材質。`mesh-data.npz` 為 STL/3MF/Blender/render 的同一網格基準。六圖由此網格生成；各圖旁 render.json 綁定網格及腳本 hash。重建 QA 在新暫存目錄執行程式，比對頂點、面、材質陣列與 STL hash。3MF ZIP 容器時間可不同，不作無意義的整 ZIP 位元判準。

重繪 PNG 只放暫存目錄。現行校驗以 1200 × 900 完整 RGBA 像素比對無失真 WebP，不要求 PNG 檔案編碼位元相同。[歷史套件](https://github.com/hplin50643/taiwan-buildings-3d/tree/261bb738f8297916cb505e00de52d05122796c1a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%95%8F%E5%AF%A6%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/mitust-dahua-bridge)保有原圖及原校驗證據，可選加 `--archive-dir 歷史模型目錄` 核對。
