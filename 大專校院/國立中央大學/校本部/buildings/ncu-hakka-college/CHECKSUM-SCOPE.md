# 現行展示與校驗

現行 SHA256SUMS 校驗本包檔案。五個角度各有 640 px 展示圖與無失真全尺寸 WebP；DISPLAY-WEBP.json 記錄原 PNG 檔案、解碼 RGBA 及 WebP 校驗碼。

在暫存資料夾放入原 scene.blend、model.stl 和 build_appearance.py，按 APPEARANCE.md 以 Blender 4.3.2 重繪，再執行：

    python verify_display_webp.py --renders /absolute/rebuild/appearance

需 Pillow。校驗重繪像素與無失真 WebP；暫存 PNG 不需放入主分支。

轉檔前的上廊修正版本見[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/34477d572d7e28a36019a3074a690b79060a4cab/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-hakka-college)。原中性工程預覽、GALLERY-FLOOR-FREEZE-MANIFEST.json、BASELINE-CHECKSUM-AUDIT 與 qa/gallery-floor-previous 保留原始紀錄，當時的原 PNG 與校驗範圍不代表現行展示檔。較舊的 42 筆原校驗仍見 [固定 QA 副本](qa/gallery-floor-previous/SHA256SUMS)。
