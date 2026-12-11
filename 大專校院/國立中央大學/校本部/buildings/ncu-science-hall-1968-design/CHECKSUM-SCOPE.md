# 展示與校驗範圍

- [現行 SHA-256 清單](SHA256SUMS)可從本資料夾執行 `sha256sum -c SHA256SUMS`。
- 全解析度 WebP 與原始展示 PNG 的解碼 RGBA 像素及尺寸一致；640 px WebP 僅供網頁展示。逐圖尺寸、原 PNG 雜湊、像素雜湊及現行 WebP 檔案雜湊見 [展示校驗紀錄](display/preview-proof.json)。
- 原有 `RENDER-BINDING.json`、`DOC-QA.json`、`BRIDGE-DETAIL-QA.json` 與 `freeze-manifest.json` 保持原樣，是切換前交付的證據；其中提及的 PNG／README 對應上述歷史提交，不是現行檔名或校驗承諾。[歷史校驗清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/SHA256SUMS)。
- 渲染程式仍輸出 PNG，可於另備的暫存目錄重建。按原順序執行 `render_model.py`、`render_bridge_detail.py`，再執行 `python3 verify_display.py --rerenders <暫存目錄>` 逐圖比對 RGBA；不用提交這些中間 PNG。
- 僅更換現行預覽的儲存及展示方式，未變更原設計模型、材質、尺度、攝影機或模型來源限制。

## 歷史 PNG

- [`back.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/back.png)
- [`bridge-detail.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/bridge-detail.png)
- [`east.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/east.png)
- [`entrance-detail.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/entrance-detail.png)
- [`front.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/front.png)
- [`lecture-detail.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/lecture-detail.png)
- [`preview.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/preview.png)
- [`rear.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/rear.png)
- [`top.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/top.png)
- [`west.png`](https://github.com/hplin50643/taiwan-buildings-3d/blob/ecdc3f817c88464b5b44dd61cc554f5975b4e1f2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-science-hall-1968-design/west.png)
