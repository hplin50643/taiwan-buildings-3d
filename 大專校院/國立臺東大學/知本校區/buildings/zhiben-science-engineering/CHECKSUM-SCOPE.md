# 現行與歷史校驗

- [現行 SHA-256](DISPLAY-SHA256SUMS) 驗證實際存放的模型、WebP、說明與工程資料。執行 `python verify_display.py` 核對像素；加 `--rebuild` 在暫存目錄重繪後核對，無須保存本次已替換的 PNG。
- [改用縮圖前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/4488acb382a1aeb0dcf00f96656d60c68f1905da/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-science-engineering) 保留十張原展示 PNG、舊 SHA256SUMS、當時的公開版清單與比對紀錄。原工程 QA 內容不變，含舊 PNG 的條目請對照固定版，不用於校驗目前路徑。
- 根目錄舊 `preview.png` 及原單色 `previews/*.png` 仍屬工程版代表圖或雜湊清單紀錄，不在現行展示表使用。保留 STL、3MF、Blender 和重建基準資料。
- [渲染與雙層 WebP 對照](display/thumbnail-proof.json) 記錄固定版原 PNG 的 SHA-256、全尺寸無損圖的 RGBA SHA-256、以及 640px 縮圖檔案 SHA-256。學校與校區共用的前斜視圖與本版縮圖逐位元組相同。

[返回模型說明](README.md)
