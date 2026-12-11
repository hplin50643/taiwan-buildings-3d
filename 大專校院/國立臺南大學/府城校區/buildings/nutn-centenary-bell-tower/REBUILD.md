# 重建

Python 3、numpy、trimesh、manifold3d；渲染使用 Blender 4.3.2。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b -t 4 -P render_model.py
blender -b scene.blend -P verify_scene.py
python verify_render_bindings.py --check-rendered
```

`build_model.py` 中的名義數值、`P` 與構造函式可編輯；`parameters.json` 是本次主要參數摘要，不是外部輸入設定檔。不需要下載原始照片。布林結合後先消除微小共面接縫，再於 0.01 mm 網格以 manifold3d 重新建構連通拓樸；顏色按原施工面三角形中心的最近鄰確定性映射。此清理不是量測精度宣稱。隱藏施工分件保留原始重疊關係，不當作可直接列印的獨立零件集合。

已發布的現行檔案可直接用 `sha256sum -c SHA256SUMS` 及 `python verify_render_bindings.py` 驗證。上面的重建流程請在副本執行；Blender 生成的 PNG 是重繪暫存，不列入現行發布。測試改比較解碼後的 RGBA 像素及相機設定。既有 PNG 位元雜湊只對應歷史版本。詳見[校驗範圍](CHECKSUM-SCOPE.md)。
