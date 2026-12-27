# 驗證資料閱讀順序

1. independent/QA-RESULT.json：這份凍結模型的獨立結論與限制。
2. INDEPENDENT-QA.md：檢查方法、原始 strict=false 的保留方式，以及未試印限制。
3. source-review/：最終九圖與原始模型的建築來源／外觀審查。
4. v15-full/ 與 v15-recorded-rays/：作者的原始數值資料及每一個 actualhex 警示的精確補證。
5. independent/geometry/：獨立重跑的原始數值、完整射線、切片與全部精確接觸證據。
6. [固定版本的控制封包](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E4%BA%9E%E6%9D%B1%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/aeust-youxiang-building/qa/controls/controls.tar.xz)、[逐項索引](controls/controls-index.json)及安全重播驗證。

請從儲存庫根目錄依[歷史 QA 操作方式](../../../../../../tools/README.md#歷史-qa)還原固定版本，將原封包和對應索引一起驗證。

```sh
python tools/run_historical_qa.py \
  "大專校院/亞東科技大學/校本部/buildings/aeust-youxiang-building" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 \
  -- python -B qa/tools/archive_verify.py --archive qa/controls/controls.tar.xz --index qa/controls/controls-index.json
```

這次執行的解包輸出位於暫存副本；需要逐項檢視時，可在同一次執行中讀取輸出，或在另建的固定版本副本重現。

7. PUBLICATION-BINDING.json 與 EVIDENCE-COVERAGE.json：每個公開原 bytes 的來源對照，以及所有原始結果的覆蓋／私有省略理由。

公開範圍僅由最終明確清單決定。執行日誌、未清理原 PNG、歷次未採用版本與診斷失敗均留在私人備份，不會用修改後的報告取代原始科學輸出。工具控制通過、來源外觀 GO、數值 strict 結果與此模型的有限範圍補證是不同欄位，應一併閱讀。
