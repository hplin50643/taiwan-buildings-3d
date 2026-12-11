# F 棟展示圖與校驗範圍

- 目前版本可執行 `sha256sum -c SHA256SUMS`，查驗模型、程式、保留的歷史紀錄和新展示檔案。另裝 Pillow 後，`python verify_display.py` 可檢查十張全尺寸 WebP 的解碼像素及模型、QA 綁定。見 [現行雜湊清單](SHA256SUMS) 與 [展示圖核對清單](display/preview-proof.json)。
- [上一版無字原始 PNG、README 與校驗表](https://github.com/hplin50643/taiwan-buildings-3d/tree/d86866437bdf763f1f6cb4b526e21f8e612ff17b/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-dormitory-f-1987-design) 仍可在固定提交下載。現行分支不留重複展示 PNG；原圖編碼雜湊在 `NO-TEXT-QA.json`。
- 原封存 `freeze-manifest.json`、`RENDER-BINDING.json` 的帶字預覽屬於 [更早的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/18b1d2f072f02770d3008be2b45f95abf78253be/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-dormitory-f-1987-design)；十張原圖、原雜湊表、渲染程式和場景的 13 個歷史落差項目皆對到該版。`DOC-QA.json` 綁定的是上一版 README 與圖片順序，並未重寫。
- 本次只改展示格式和連結，不變更歷史設計的來源、限制、材質或網格；不構成現況測繪或實體試印驗證。
