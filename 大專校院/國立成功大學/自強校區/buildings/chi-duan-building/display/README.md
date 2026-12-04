# 現行彩色模型展示圖

已用交付的彩色網格與配色在 Blender 4.3.2 重繪，逐圖比對原尺寸 PNG 的 RGBA 像素後製作 WebP 縮圖。正面斜視、背面斜視、西面、東面已改用尺寸與解碼 RGBA 完全相符的無失真 WebP，點縮圖可放大；其餘目前仍使用原尺寸 PNG。舊單色圖保留為歷史資料，不列入圖廊。

目前模型、放大圖和縮圖的 SHA-256 與影像像素資訊見 [render-proof.json](render-proof.json)。幾何、材色及 QA 未更動，未實體試印。

[轉換前的 PNG 和當時的 QA 紀錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/df355ae19dd1c39fb16c8f1a08f629be22aebc28/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E8%87%AA%E5%BC%B7%E6%A0%A1%E5%8D%80/buildings/chi-duan-building)固定於原提交。原有 QA／凍結清單中的 PNG 雜湊是該次交付的歷史證據；目前檔案依 [SHA256SUMS](../SHA256SUMS) 核對，暫存重繪則與放大圖比較解碼後的 RGBA SHA-256。

在有 Pillow 的 Python 環境執行 `python display/verify-rendered.py REPLAY_DIR` 可核對十張圖。請先在獨立暫存目錄用 Blender 4.3.2 執行 `render_color.py`（旁置 `color-mesh.npz` 與 `palette.json`），將該目錄作為 `REPLAY_DIR`；無需把生成的 PNG 提交。
