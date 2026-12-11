# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS)：模型、校驗工具、文件和 WebP。安裝 Pillow 後執行 `python verify_display.py` 可核對模型及完整 WebP 的解碼像素；如在副本重繪 PNG，可另外比對原像素。不用歷史檔案清單驗證當前 README。
- [轉換前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/d7085bb8f457da68ad8e6ebd34bf0fb0f6d0f273/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E8%97%9D%E8%A1%93%E5%A4%A7%E5%AD%B8/%E5%AE%98%E7%94%B0%E6%A0%A1%E5%8D%80/buildings/tnnua-antiquities-conservation) 留存十張彩色、三張早期單色 PNG 和原兩份歷史 README；`FREEZE-MANIFEST.json`、`hash-manifest.json` 和原 QA 是歷史證據。
- [預覽轉換證據](display/preview-proof.json) 逐檔保存原始檔雜湊和模型、WebP 的對應。模型僅左獨立斜牆 48 原面補色，其他區域仍未完成，不是實測或全色；未試印。
