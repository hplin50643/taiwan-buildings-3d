# 目前展示與歷史校驗

目前套件以 [SHA256SUMS](SHA256SUMS) 確認檔案完整，以 [preview-proof.json](display/preview-proof.json) 確認原模型綁定、十個角度的 PNG SHA-256 和解碼 RGBA SHA-256。640 px WebP 為展示縮圖；同角度的 1200 × 900 WebP 為無損大圖。重新渲染、原始無文字 PNG 及無損 WebP 的解碼 RGBA 完全相同；PNG 編碼位元組不必相同。模型、幾何、材質及原有驗證紀錄未變。

現行 `NO-TEXT-QA.json` 及 `DOC-QA.json` 留作[本次轉檔前的無文字 PNG 展示階段](https://github.com/hplin50643/taiwan-buildings-3d/tree/44d0526cbd1d4e523f8ec4c5e6a20733f6e0438e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-dormitory-e-1987-design)的原始紀錄，不作新版 README 或 WebP 編碼的 SHA 驗證。更早有字幕的原凍結快照及 `RENDER-BINDING.json` 對應[早期發布版](https://github.com/hplin50643/taiwan-buildings-3d/tree/18b1d2f072f02770d3008be2b45f95abf78253be/%E5%9C%8B%E7%AB%8B%E5%B1%8F%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E5%85%A7%E5%9F%94%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/npust-dormitory-e-1987-design)，也不應用現行檔案比對。

若要獨立復驗：複製套件到暫存資料夾，再用 Blender 4.3.2 CPU 渲染 `render_model.py`，其 PNG 寫入暫存複本，不需加入儲存庫。使用 `python verify_display.py [暫存複本路徑]` 對照輸出的解碼像素。E 棟為歷史外觀局部重建，不代表現況、竣工認證、地下道重建或實體試印。
