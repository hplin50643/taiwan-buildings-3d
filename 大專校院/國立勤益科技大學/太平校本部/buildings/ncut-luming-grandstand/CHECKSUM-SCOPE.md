# 現行展示與校驗

使用 SHA256SUMS.txt 校驗現行檔案。七個角度各有 640 px 展示圖與無失真全尺寸 WebP；DISPLAY-WEBP.json 記錄原 PNG 檔案、解碼 RGBA 及 WebP 校驗碼。

在暫存資料夾放入原 scene.blend、model.stl、build_appearance.py，按 APPEARANCE.md 使用 Blender 重繪，再執行：

    python verify_display_webp.py --renders /absolute/rebuild/appearance

需 Pillow。校驗重繪像素與無失真 WebP；暫存 PNG 不需放入主分支。原中性預覽、同相機前版對照、歷史 QA 保留；appearance-freeze.json 及 appearance-review-v2 的舊 PNG 校驗可在[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/639d024552da27911f59d71f1d7cdc1d23178a36/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%8B%A4%E7%9B%8A%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%A4%AA%E5%B9%B3%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncut-luming-grandstand)重現，不當作現行圖檔清單。
