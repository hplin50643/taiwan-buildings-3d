# 展示圖與校驗範圍

- [現行 SHA-256](SHA256SUMS) 核對本版模型、文件及 WebP。由本目錄執行 `sha256sum -c SHA256SUMS`。
- [展示圖校驗清單](display/preview-proof.json) 記錄原 PNG 檔案 SHA-256、尺寸、解碼 RGBA 及新 WebP 檔案 SHA-256。縮圖僅供展示；無損大圖可逐像素驗證。安裝 Pillow 後執行 `python verify_display.py`。
- 如需重繪，先把原 `render_color.py`、`color-mesh.npz` 與 `palette.json` 複製到隔離資料夾，再以 Blender 4.3.2 執行渲染；PNG 是暫存輸出。用 `python verify_display.py <重繪資料夾>` 核對。
- `NO-TEXT-QA.json`、`DELIVERY-QA.json` 保留原證據，舊 SHA 對應[本次更新前的無字 PNG 與說明](https://github.com/hplin50643/taiwan-buildings-3d/tree/d86866437bdf763f1f6cb4b526e21f8e612ff17b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-atmospheric-science-b)；`FREEZE-MANIFEST.json` 對應[更早的封存版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/18b1d2f072f02770d3008be2b45f95abf78253be/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/ntu-atmospheric-science-b)。不把這兩種記錄當作現行 WebP 的檔案雜湊。
- `previews/` 與原單色說明保留原用途。這次未更動模型、渲染程式或試印狀態。
