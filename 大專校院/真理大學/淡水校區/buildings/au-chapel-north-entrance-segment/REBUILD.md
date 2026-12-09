# Rebuild

Python 3.12 with packages in requirements.txt:

    python build_model.py
    python validate_model.py
    blender -b -t 4 --python render_model.py -- --out /absolute/path/to/package

The build writes model.stl, model.3mf, mesh-data.npz, editable-parts.json, construction-parts.json and build-summary.json. Geometry is authored from nominal photographic proportions, not measured building dimensions.

A deterministic exact-coordinate weld removes repeated float32 vertices from Boolean output; zero-area triangles are removed while preserving face material IDs. QA checks the resulting topology and the exact STL/3MF correspondence. Rebuild verification must compare mesh values and not rely on ZIP timestamps.

Blender renders the actual output mesh, stores editable pre-union components hidden, and saves scene.blend. Reference photos are not embedded. The hidden construction parts overlap by design; only the visible union mesh is the validated printable representation.

Front faces negative local Y. The north designation follows the official architectural description, not a measured compass bearing.

## 現行展示圖

在獨立暫存資料夾重建，不將 Blender 暫時生成的 PNG 放回現行模型包。以含 Pillow 12.3.0 的 Python 執行 `python verify_display_webp.py --renders /absolute/path/to/package/previews`，比對全尺寸 WebP 的解碼 RGBA、尺寸、縮圖及檔案 SHA-256。

原 PNG、歷次審核與原 SHA256SUMS 見 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/290fe504b47e08e3071185fb3079020d7e2b262d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E7%9C%9F%E7%90%86%E5%A4%A7%E5%AD%B8/%E6%B7%A1%E6%B0%B4%E6%A0%A1%E5%8D%80/buildings/au-chapel-north-entrance-segment)；歷史 QA 內的 PNG 檔名是原重建輸出，不是這份現行展示清單。原 SOURCE-VISUAL-QA.json 內 README 雜湊屬於當時審閱版，不是現行 README 雜湊；不更寫原審閱紀錄。
