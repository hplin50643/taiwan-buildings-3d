# 重建與校驗

安裝 `requirements.txt` 所列套件後，在模型資料夾執行：

```sh
sha256sum -c SHA256SUMS
python verify_render_bindings.py
tmp="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$tmp/"
blender -b --factory-startup --python-exit-code 1 --python render_model.py -- --out "$tmp"
python verify_render_bindings.py --render-dir "$tmp"
```

渲染器保留原本的 PNG 輸出，只寫入暫存目錄。既有六張全尺寸 WebP 仍在 `display/`，不重複存放。現行檢查驗證網格、渲染器、視角、尺寸與全解析度 RGBA 像素；不以 PNG 壓縮位元組是否相同判定新圖。原 PNG、原始雜湊及驗證報告可在[遷移前封存](https://github.com/hplin50643/taiwan-buildings-3d/tree/57ee3bd5fae6394c97ee6800a87e0d95d71dcf3c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-li-dorm-front-facade-segment)取得。

若要重建幾何，請在套件副本執行 `python verify_rebuild.py`、`python validate_model.py` 及 `blender -b --python-exit-code 1 --python verify_scene.py`；這些程式會寫入副本的 QA 報告。這些檢查不等同於切片或實體試印。

此模型不需原始照片即可從程式重建；局部正面為 −Y，不主張地理方位。
