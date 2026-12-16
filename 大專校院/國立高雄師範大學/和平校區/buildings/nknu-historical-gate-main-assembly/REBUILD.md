# 重建

Python 3、numpy、trimesh、manifold3d、Pillow；渲染使用 Blender 4.3.2。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b --python-exit-code 1 --python verify_scene.py
work=$(mktemp -d)
cp mesh-data.npz editable-parts.json construction-parts.json render-manifest.json "$work/"
blender -b -t 4 --python-exit-code 1 --python render_model.py -- --out "$work"
python verify_preview_pixels.py --render-dir "$work"
```

`build_model.py` 中的名義數值、`P` 與構造函式可編輯；`parameters.json` 是本次主要參數摘要，不是外部輸入設定檔。不需要下載原始照片。布林結合後先消除微小共面接縫，再於 0.01 mm 網格以 manifold3d 重新建構連通拓樸；顏色按原施工面三角形中心的最近鄰確定性映射。此清理不是量測精度宣稱。隱藏施工分件保留原始重疊關係，不當作可直接列印的獨立零件集合。

原生重繪 PNG 只寫入暫存目錄。[現行像素校驗](PREVIEW-PIXELS.json)比對六張無失真 WebP 的完整 RGBA 與尺寸；可選加 `--archive-dir 歷史模型目錄` 核對原始 PNG。舊 `verify_render_bindings.py` 只適用於[轉換前版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/2fcef2a198a55ecba49daca7ef007bc3317130fe/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%B8%AB%E7%AF%84%E5%A4%A7%E5%AD%B8/%E5%92%8C%E5%B9%B3%E6%A0%A1%E5%8D%80/buildings/nknu-historical-gate-main-assembly)，原程式及證據不改寫。
