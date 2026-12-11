# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS) 覆蓋發布模型、WebP 與文件。`python verify_display.py` 核對十張圖檔、無損圖解碼像素與清單；Pillow 為驗證依賴。
- [轉換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/befe5377c1d7fed6ce0c2ad80038c1096d773168/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E8%97%9D%E8%A1%93%E5%A4%A7%E5%AD%B8/%E5%AE%98%E7%94%B0%E6%A0%A1%E5%8D%80/buildings/tnnua-music-complex) 留存十張局部補色與三張較早單色 PNG，也保留相同內容的舊 README.zh-TW。`FREEZE-MANIFEST.json`、`hash-manifest.json` 和原 QA 是歷史證據，不當作現行清單執行。局部補色保留原 6,662 面（突出練習室四根前梃共 8 面淺灰，其他 6,654 面中性），未試印。
- [預覽校驗證據](display/preview-proof.json) 對應重繪的各個角度。參考照片不隨模型公開。
