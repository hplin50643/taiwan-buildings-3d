# 重建

安裝 `requirements.txt` 所列套件後，在模型資料夾確認既有交付並於暫存資料夾重渲染：

```sh
sha256sum -c SHA256SUMS
python verify_render_bindings.py
tmp="$(mktemp -d)"
cp mesh-data.npz editable-parts.json construction-parts.json "$tmp/"
blender -b --factory-startup --python-exit-code 1 --python render_model.py -- --out "$tmp"
python verify_render_bindings.py --render-dir "$tmp"
```

`render_model.py` 保持原流程，在暫存目錄產生 PNG；它不會改動已發布的 WebP。現行驗證核對原網格、渲染器、相機、尺寸與完整 RGBA 像素，不要求新 PNG 的壓縮位元組與歷史檔相同。原圖、原始檔案雜湊及重建流程見[遷移前封存](https://github.com/hplin50643/taiwan-buildings-3d/tree/6b89e1c1630beae52222758de22a935c30185efa/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-demo-building-frame-2014)。

如需重建幾何，在套件副本執行 `python verify_rebuild.py`（逐一比較頂點、面、材質索引與 STL SHA-256）、`python validate_model.py` 與 `blender -b --python-exit-code 1 --python verify_scene.py`；這些驗證程式會更新副本內的 QA 檔。幾何與材料由程式產生，不依賴參考照片或網路。

局部單位為作者名義比例，1 單位 = 7 模型 mm，非 1:真實量尺。展示底板為作者支撐；實際建築尺寸不由模型比例反推。
