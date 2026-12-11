# 現行展示檔校驗與原始歷程

- 現行公開包由 [SHA256SUMS](SHA256SUMS) 校驗。這次只將八張模型圖與一張獨立自繪平面關係圖改為 WebP；模型、材質、幾何、軟體、來源與 QA 原件不變。
- [固定版本原始 PNG、原 SHA256SUMS 與 README](https://github.com/hplin50643/taiwan-buildings-3d/tree/44d0526cbd1d4e523f8ec4c5e6a20733f6e0438e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%8D%97%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E5%A4%A7%E6%9E%97%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nhu-chengjun-hall) 可追溯。歷史 `FROZEN.json` 與 `qa/` 記錄的是當時的候選／發布流程；其中舊候選的 README 與 checksum 和此固定版本的公開 README 排版不一致，不是現行圖像校驗來源。該候選的原 README、checksum 與 manifest 已從[初始發布的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/92b10e470e825f83bf1c937f52c10eeb043df124/%E5%8D%97%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E5%A4%A7%E6%9E%97%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nhu-chengjun-hall)核對相符。沒有把歷史證據重簽為本次發布。現行 manifest 的 `repository_check` 與 `status` 保留初次建檔時的紀錄，非今日 GitHub 狀態；本次只更新其中的展示資產路徑。
- [展示圖證據](display/preview-proof.json) 分開記錄原檔、全尺寸無損圖、縮圖與像素摘要。Blender 4.3.2 Cycles 重繪八個視角；平面圖由原獨立 Pillow 腳本重繪。全尺寸 WebP 與原 PNG 的解碼 RGBA 以及新重繪相同；小圖只作頁面展示。
- Blender 場景的 `//previews/front.png` 是原本的**輸出**預設項，不是貼圖或開啟模型所需輸入。原渲染／自繪腳本的 PNG 都在暫存副本生成，無需把中間檔提交。
- 驗證：在此目錄執行 `sha256sum -c SHA256SUMS` 與 `python verify_display.py`；要另外核對重繪，把八個視角與自繪圖放在同一暫存目錄的 `previews/` 下，再執行 `python verify_display.py <重繪資料夾>`。
