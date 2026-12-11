# Complete local rebuild recipe

Tested Python 3.12, numpy 2.5.4, trimesh 5.2.0, manifold3d 3.5.4; Blender 4.3.2 with bundled numpy. Standard library: pathlib/json/zipfile/xml.etree.ElementTree/struct/argparse/math. Rendering uses Blender bpy/mathutils, Cycles CPU, 4 threads, 32 samples, seed 0; no fonts, image textures, external models, or network resources needed. See requirements.txt for geometry Python packages.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build_model.py
.venv/bin/python validate_model.py
blender -b -t 4 --python render_model.py -- --out "$PWD"
blender -b scene.blend --python verify_scene.py
```

Run from the unpacked output directory. Blender is a separate system installation, not installed by pip; `numpy` needs to be available in Blender's Python. Source geometry rebuild regenerates `mesh-data.npz`, STL, 3MF, construction-parts.json, editable-parts.json and build-summary.json. Render rebuild creates scene.blend, render-manifest.json and six preview PNGs. Scene references only local relative output path, no third-party assets. Editable authored components overlap by design and are hidden; print/export the unified visible mesh, not all hidden components.

QA pass is not printability or fidelity certification. Any rebuild invalidates existing SHA256SUMS/manifest and independent visual-review hashes; rerun geometry/scene checks, inspect actual images again, then regenerate hashes/package. Renderer/hardware/library versions can change binary results; no bit-identical render promise.

已發布的現行檔案可直接用 `sha256sum -c SHA256SUMS` 及 `python verify_display.py` 驗證。上面的重建流程請在副本執行；Blender 生成的 PNG 是重繪暫存，不列入現行發布。測試改比較解碼後的 RGBA 像素及相機設定。既有 PNG 位元雜湊只對應歷史版本。詳見[校驗範圍](CHECKSUM-SCOPE.md)。
