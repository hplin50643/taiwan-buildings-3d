# 現行展示與校驗

使用 SHA256SUMS 校驗現行檔案。七個角度各有 640 px 展示圖與無失真全尺寸 WebP；DISPLAY-WEBP.json 記錄原 PNG 檔案、解碼 RGBA 及 WebP 校驗碼。

在暫存資料夾放入原 scene.blend、model.stl、build_appearance.py，按 APPEARANCE.md 使用 Blender 重繪，再執行：

    python verify_display_webp.py --renders /absolute/rebuild/appearance

需 Pillow。校驗重繪像素與無失真 WebP；暫存 PNG 不需放入主分支。原中性預覽、同相機前版對照、歷史 QA 保留；appearance-freeze.json 及 appearance-review-v2 的舊 PNG 校驗可在[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/3c502ce190460422517517c2242c3aec21b2692e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%B1%B1%E5%A4%A7%E5%AD%B8/%E8%A5%BF%E5%AD%90%E7%81%A3%E6%A0%A1%E5%8D%80/buildings/nsysu-administration)重現，不當作現行圖檔清單。
