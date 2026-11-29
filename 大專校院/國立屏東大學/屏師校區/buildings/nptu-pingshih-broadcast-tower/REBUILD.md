# 重建
Python 3、numpy、trimesh、manifold3d（實際環境版本見 requirements.txt）與 Blender 4.3.2。

本機先驗現行 WebP（需 Pillow）：
```sh
python verify_display_webp.py
```

若要另重建幾何與重繪，請在模型目錄操作；所有 Blender 輸出寫到新臨時目錄，不覆蓋跟蹤檔案。建模與數值檢查仍請用獨立工作副本執行。
```sh
temp_render="$(mktemp -d)"
cp mesh-data.npz construction-parts.json editable-parts.json "$temp_render/"
blender -b -t 4 --factory-startup --python-exit-code 1 --python render_model.py -- --out "$temp_render"
python verify_display_webp.py --rerender "$temp_render"
```

在獨立模型副本可跑 `python build_model.py`、`python validate_model.py`、`python verify_rebuild.py`、`blender -b -t 4 --python verify_scene.py`。重建不需要原始參考照；SCALE=1 指模型毫米，不是實物 1:1。頂點、面、材色與 STL SHA-256 需精確相同；3MF 另核幾何與材色，不要求 ZIP 時間戳一致。

現行展示校驗同時檢查 WebP 檔案雜湊、模型與渲染程式雜湊、解碼 RGBA；指定暫存重繪後另對照相機、解析度與像素，不比對 PNG 壓縮位元組。舊 `verify_render_bindings.py` 與原 QA 使用 PNG；要跑原版驗證，請從[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/01629d26c20575d012143e876652dcf716497ede/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E5%B1%8F%E5%B8%AB%E6%A0%A1%E5%8D%80/buildings/nptu-pingshih-broadcast-tower/REBUILD.md)另建副本。
