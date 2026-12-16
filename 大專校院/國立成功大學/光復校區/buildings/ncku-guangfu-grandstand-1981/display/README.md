# 現版模型展示圖與校驗

[返回模型主頁](../README.md#模型預覽)。頁面內是既有 640px WebP 縮圖；點圖開啟同一視角的 1200 × 900 無失真 WebP。模型、幾何、材質及來源權利說明均未變更。

- [現行大圖校驗](full-size-webp-proof.json)記錄大圖檔案與解碼 RGBA 的 SHA-256；[展示目錄校驗](SHA256SUMS)另核對縮圖與說明。
- [既有渲染紀錄](render-proof.json)及[原 PNG 綁定報告](../RENDER-BINDING-QA.json)對應[固定 PNG 歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/3a86be9fbf10c049739d32d8284e3823f9d91746/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%85%89%E5%BE%A9%E6%A0%A1%E5%8D%80/buildings/ncku-guangfu-grandstand-1981/previews)，原始位元組與校驗碼未改寫。[原始 README 校驗報告](../PUBLICATION-DOC-QA.json)則對應[首次發布版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/e0cc0efac69b1a570050bdb0dccf975f54dc847f/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%85%89%E5%BE%A9%E6%A0%A1%E5%8D%80/buildings/ncku-guangfu-grandstand-1981)，不是現行文檔的校驗。
- 從固定 PNG 歷史版本取得 `previews` 目錄後，使用 Python（需 Pillow）及 Blender 4.3.2，在模型目錄執行 `python verify_preview_pixels.py --historical-previews /path/to/archived/previews`。程式會核對封存 PNG、在暫存執行原綁定校驗，並重繪現行模型比較像素。新重繪的 PNG 文字中繼資料可能不同，不以其編碼雜湊替代原始封存證據。
