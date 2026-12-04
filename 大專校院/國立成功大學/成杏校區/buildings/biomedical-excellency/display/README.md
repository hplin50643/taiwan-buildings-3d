# 現行彩色模型展示圖

使用交付的彩色網格與配色，以 Blender 4.3.2 重繪十張預覽；逐圖比對尺寸與解碼後 RGBA 像素後製作 WebP 縮圖。點縮圖可開原尺寸圖；正面斜視、背面斜視、正面、西面、東面、背面與屋面細節已改用無失真 WebP，頂面、入口與左高凹口暫用 PNG。舊單色圖與工程 QA 保留為歷史紀錄，不列入現行圖廊。

[轉換前的 PNG 和當時的 QA](https://github.com/hplin50643/taiwan-buildings-3d/tree/804c2914021221e0247043ce3998f51720eee9e3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E6%9D%8F%E6%A0%A1%E5%8D%80/buildings/biomedical-excellency)固定於原提交。各圖原 PNG 雜湊、現行圖檔 SHA-256 與 RGBA 像素 SHA-256 見 [render-proof.json](render-proof.json)，目前檔案見 [SHA256SUMS](../SHA256SUMS)。幾何、材色和來源未更動，未實體試印。

若要重繪查核，先在獨立暫存目錄用 Blender 4.3.2 執行 `render_color.py`，旁置 `color-mesh.npz` 與 `palette.json`。再於有 Pillow 的 Python 環境以 `python display/verify-rendered.py REPLAY_DIR` 核對十張圖，將暫存目錄作為 `REPLAY_DIR`；不用提交生成的 PNG。
