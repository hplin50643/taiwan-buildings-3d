# 雲山亭預覽驗證

- 兩份 README 的六張縮圖不變；放大圖是 1200 × 900 的無失真 WebP。
- [現行像素清單](PREVIEW-PIXELS.json)記錄 WebP 檔案 SHA-256 與解碼後 RGBA SHA-256。照片參考、模型、相機、材質和原始渲染證據都未變。
- [原始 PNG 與舊校驗程式](https://github.com/hplin50643/taiwan-buildings-3d/tree/7d2e2b19894284f558e1a3370ed97070592a19eb/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%8F%AF%E6%A2%B5%E5%AD%B8%E6%A0%A1%E8%B2%A1%E5%9C%98%E6%B3%95%E4%BA%BA%E8%8F%AF%E6%A2%B5%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/hfu-yunshan-pavilion)固定在歷史版本。原 PNG 的檔案雜湊只適用於當時的編碼；本批比較的是完整的 RGBA 像素。
- 用 Python 安裝 Pillow 後，執行 `python verify_render_bindings.py`。以 Blender 4.3.2 執行原渲染程式的 `--out` 選項時，先把網格、可編輯零件、構造零件及相機清單複製到暫存目錄，再用 `python verify_render_bindings.py --render-dir 暫存目錄` 核對重繪；原 PNG 可用 `--archive-dir 歷史模型目錄` 一起核對。重繪 PNG 只留在暫存目錄。

這項核對不代表已實體試印。
