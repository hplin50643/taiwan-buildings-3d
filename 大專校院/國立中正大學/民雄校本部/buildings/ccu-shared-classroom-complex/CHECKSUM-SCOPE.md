# 當前模型交付校驗範圍
根SHA256SUMS僅核驗明列的當前外觀模型、材質、必要重建腳本、七組現行 WebP 縮圖與無失真大圖、顯示校驗清單及程式、README及本說明；不自包含、不列研究審核清單，也不驗證未列檔案。
既有其他模型、工程報告、APPEARANCE與歷史審核未刪除；其摘要、數量與結論仍只屬各自原版本，不將舊摘要冒稱吻合本次更新。當前局部修正以README末段為準，未新增工程或試印認證。
來源照片、私人比較與完整審核工作資料不在本次公開交付範圍。重建腳本依既有模型幾何使用，幾何原件保持不變。

暫存重建：將原始中性場景 `scene.blend`（彩色產生流程仍需使用）與其相依檔複製至暫存目錄，執行原 `build_appearance.py`，再執行 `python verify_display_webp.py --renders /absolute/rebuild/appearance`（Pillow 12.3.0）。比對七張重繪的解碼 RGBA、尺寸及全尺寸 WebP；暫存 PNG 不回填現行模型包。

現行交付校驗以本頁與 SHA256SUMS 為準，`appearance-freeze.json` 及舊審核紀錄仍描述歷史 v2，未重新簽發。原 v3 展示 PNG 和舊雙語檔名可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/95d72da8844aa541b4ef65a26a4ec21537e9552f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E6%AD%A3%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ccu-shared-classroom-complex)取回；保留原中性 `previews/` 及歷史對照與幾何工程驗證。剩餘現行 README 整合兩個版本，未移除舊版獨有內容。
