# 現行及歷史校驗

- [現行 SHA-256](SHA256SUMS) 核驗模型、文件與 WebP。安裝 Pillow 後執行 `python verify_display.py` 可檢查完整尺寸 WebP 的像素與現行清單；在副本重繪後加 `--check-rendered` 核對暫存 PNG 的解碼像素。
- [WebP 統一前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/ca2ade22ee61e98e8746852fee51e7756ca4c7e7/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E5%A4%A7%E5%AD%B8/%E5%BA%9C%E5%9F%8E%E6%A0%A1%E5%8D%80/buildings/nutn-art-historical-three-wings) 留存正面、中庭正立面、頂視 PNG，以及當時已使用的三張無損 WebP。[更早的原始發布版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/870b9b96c4638755150001d7f323a74340406521/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E5%A4%A7%E5%AD%B8/%E5%BA%9C%E5%9F%8E%E6%A0%A1%E5%8D%80/buildings/nutn-art-historical-three-wings) 留存另一組三張原始 PNG；歷史用 `export_display_webp.py` 僅對應那三張的轉檔流程。
- [六角度預覽證明](display/preview-proof.json) 記錄原檔位元雜湊、1200 × 900 RGBA 像素雜湊及縮圖檔案雜湊。[原外觀審閱](visual-review.json) 仍是歷史證據。
- 這是 2024 年 8 月部分拆除前的歷史近似，不是現況。模型、材質與估計限制未改，未實體試印。

[返回模型說明](README.md)
