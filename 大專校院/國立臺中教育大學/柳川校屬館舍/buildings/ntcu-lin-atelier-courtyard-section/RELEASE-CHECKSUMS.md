# 發布版校驗與版本範圍

現行僅局部補色：染色 74 面（原正面 48＋靠門窗框 −X 外頰 26），中性 5,176 面，共 5,250 面；原幾何不變，模型數不增加。原狀文字與舊 QA 留作歷史紀錄。現行材質統計見 `appearance-materials.json`，本次幾何、材質、來源及預覽驗證以 `CHEEK-QA.json`、`CHEEK-SOURCE-SCOPE.json` 與 `CHEEK-PREVIEW-RECEIPTS.json` 為準。舊版可由公開原件重建基準 ZIP 查閱。

- `sha256sum -c SHA256SUMS`：校驗本次發布清單（不含校驗檔自身）。
- `FREEZE-MANIFEST.json`：現行發布檔案清單與 SHA-256，排除自身及外層 `SHA256SUMS`。
- `CHEEK-MANIFEST.json`：校驗本次發布內容，排除自身與上述兩個外層校驗檔。
- 舊版 `previews/` 附圖與原始 PNG 可於固定版本查閱，路徑見[校驗範圍](CHECKSUM-SCOPE.md)。現行十張圖採三欄 WebP 縮圖與全尺寸無失真 WebP。

原發布的 `validate_color.py` 會讀取固定版本的逐檔清單、基準 NPZ、3MF 及原始 PNG。從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)重現。

```sh
python tools/run_historical_qa.py \
  "大專校院/國立臺中教育大學/柳川校屬館舍/buildings/ntcu-lin-atelier-courtyard-section" \
  --ref 34e39fa2c875b4d0a75c056808b1fd3f8299c9e2 \
  -- python -B validate_color.py
```

現行 WebP 與其發布清單可依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)核對。

本次只改展示格式、連結與校驗清單，模型及材質交換檔位元組不變，全尺寸 WebP 與原十張展示 PNG 解碼 RGBA 逐像素相同。原始逐檔校驗和重建紀錄見 [校驗範圍](CHECKSUM-SCOPE.md)。參考原圖不公開。
