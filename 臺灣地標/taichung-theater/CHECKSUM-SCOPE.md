# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS) 覆蓋發布模型、WebP 與文件。`python verify_display.py` 核對十張圖檔、無損圖解碼像素與清單；Pillow 為驗證依賴。
- [轉換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/27d4c32e2b93e1067a76d9e9b7c360c9cbe73f35/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/taichung-theater) 留存十張彩色與兩張較早單色 PNG。`checksums.sha256`、`FREEZE-MANIFEST.json` 和原 QA 是歷史證據，不當作現行清單執行。彩色保留原 26,702 面，未試印。
- [預覽校驗證據](display/preview-proof.json) 對應重繪的各個角度。參考照片不隨模型公開。
