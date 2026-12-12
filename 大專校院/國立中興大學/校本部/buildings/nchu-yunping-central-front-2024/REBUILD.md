# 重建

Python3、requirements.txt依賴，Blender4.3。所有模型可從程式重建，不需來源照片。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b -t 4 --python render_model.py
blender -b --python verify_scene.py
```

生成檔寫回本目錄，先備份再執行。局部正面是-y，不主張地理方位。verify_rebuild在新暫存目錄重建比對。

原出圖程式在驗證用暫存副本內可照舊輸出 PNG。現行交付圖為無損 WebP；在安裝 Pillow 後執行 `python verify_published_previews.py --rerender <暫存副本>/previews`，比對完整像素而非 PNG 編碼資訊。舊 `verify_render_bindings.py` 與 `RENDER-BINDING-QA.json` 保留以驗證[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/91e385243858ddc862cba053c7dec2a4b48f8d4f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E8%88%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nchu-yunping-central-front-2024/previews)的歷史 PNG 位元組，不要把重新輸出的 PNG 寫回現行模型資料夾。
