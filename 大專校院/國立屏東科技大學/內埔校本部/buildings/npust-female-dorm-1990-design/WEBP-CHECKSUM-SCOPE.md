# 女生宿舍 1990 年原設計：展示圖校驗範圍

- 現行校驗為 [SHA256SUMS](SHA256SUMS)；[展示圖清單](display/preview-proof.json)同時列出原 PNG 檔案雜湊與解碼 RGBA 雜湊、尺寸和 WebP 檔案雜湊。
- 以原模型和原 Blender 4.3.2 程式另行重繪，核對十張歷史 PNG 的 RGBA。無損 WebP 大圖與所核對的原始像素完全一致；640 像素 WebP 縮圖僅供頁面展示。
- 原始 PNG、原 README、原 SHA256SUMS 和舊凍結文件見[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/e9ded3fdab71755596b09859fad06465385b0661/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-female-dorm-1990-design)。`DOC-QA.json`、`RENDER-BINDING.json`、`freeze-manifest.json` 保留原始位元組，核對的是固定歷史版本而非現行展示清單。
- `verify_display.py` 核對現行 WebP、原模型 SHA 與精確像素。若要重跑渲染，只在獨立目錄執行原程式，再將暫存 PNG 目錄傳給 `python verify_display.py <重繪資料夾>`；不要用它覆寫原場景。
- 1990 年原設計詮釋、幾何、材質及未實體試印等原限制不變；不是現況測繪或已建成的保證。
