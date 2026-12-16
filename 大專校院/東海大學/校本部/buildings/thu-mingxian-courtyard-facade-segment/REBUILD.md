# 重建

Python3、requirements.txt依賴，Blender4.3。所有模型可從程式重建，不需來源照片。

```sh
python build_model.py
python validate_model.py
python verify_rebuild.py
blender -b --python verify_scene.py
```

輸出覆寫本目錄生成檔；先另存舊版。前方為局部-y，不表示地理南北。verify_rebuild在全新暫存目錄重建再逐項比較，不修改原交付檔。

圖片核對（需 Pillow）：

```sh
sha256sum -c SHA256SUMS
python verify_webp_previews.py --rebuild
```

重繪僅在暫存產生 PNG，核對尺寸及 RGBA 像素；現行放大圖為 WebP，不需在交付資料夾再留下 PNG。
