# 現行展示與校驗

[SHA256SUMS](SHA256SUMS) 核對本包現行檔案。七個角度各有 640 px 展示圖與無失真全尺寸 WebP；[DISPLAY-WEBP.json](DISPLAY-WEBP.json) 記錄來源 PNG、解碼 RGBA 與 WebP 的校驗碼。

在暫存目錄將原 appearance.blend、appearance-materials.json 和 render_review.py 設於同層，以 Blender 4.3.2 重繪（見 [APPEARANCE.md](APPEARANCE.md)），再執行：

    python verify_display_webp.py --renders /absolute/rebuild/appearance

需 Pillow。校驗重繪像素與無失真 WebP；暫存 PNG 不需放入主分支。原四張中性工程預覽、審核用前／後比較 PNG、v1/v2 審核紀錄與 appearance-freeze.json 均保留。凍結清單中的原始 PNG 與文件應在[轉檔前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/98694cfb3ee4029ef91ddb6f84515b876adf7f49/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%BD%B0%E5%8C%96%E5%B8%AB%E7%AF%84%E5%A4%A7%E5%AD%B8/%E9%80%B2%E5%BE%B7%E6%A0%A1%E5%8D%80/buildings/ncue-library-entry-corner-segment)核對，不屬現行展示校驗。
