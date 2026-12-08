# 重建

在獨立目錄以Python 3及requirements.txt所列依賴，執行：
```sh
python build_model.py
python validate_model.py
blender -b -t 4 --python render_model.py
blender -b scene.blend --python verify_scene.py
```
Blender4.3.2。不要在已發布凍結包內覆寫。參考原圖不參與生成，網路不是重建依賴。

## 現行補色模型的展示驗證

在獨立暫存資料夾放入 `render_color.py`、`color-mesh.npz` 和 `palette.json`。以 Blender 4.3.2 重繪十張暫存 PNG；不要在發布資料夾內執行，因為渲染腳本也會寫出場景和審核資料。

```sh
blender -b -t 4 --python-exit-code 1 --python /path/to/scratch/render_color.py
python3 verify_display_webp.py --renders /path/to/scratch   # 需安裝 Pillow
sha256sum -c SHA256SUMS
```

全圖比對解碼後 RGBA 與尺寸，縮圖比對尺寸和透明度，並核對 WebP 檔案 SHA-256。暫存 PNG 不加入儲存庫。若不同平台重繪出現像素差異，先核查 Blender 版本與渲染設定。
