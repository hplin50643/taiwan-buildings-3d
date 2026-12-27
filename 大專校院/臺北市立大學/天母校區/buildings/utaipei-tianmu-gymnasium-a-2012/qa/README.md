# 最終 QA 證據

本件 v6 的作者與獨立 normal / Python -O 均 strict pass。未實際試印。

- [獨立 QA 總結、數值與限制](INDEPENDENT-QA.md)
- [作者原網格 QA](AUTHOR-MODEL-QA.md)
- [作者完整科學摘要](final-v6/full-qa-summary.json)
- [獨立結果](independent/QA-RESULT.json)
- [公開證據逐檔 hash 與省略項](PUBLICATION-BINDING.json)
- [可重播 controls 封包](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E8%87%BA%E5%8C%97%E5%B8%82%E7%AB%8B%E5%A4%A7%E5%AD%B8/%E5%A4%A9%E6%AF%8D%E6%A0%A1%E5%8D%80/buildings/utaipei-tianmu-gymnasium-a-2012/qa/controls/controls.tar.xz)、[索引](controls/controls-index.json)、[安全解包與兩模式逐 byte 重建驗證](controls/replay-verification.json)

作者與獨立執行的最終模型 producer JSON、壓縮 CSV、逐 Polygon 詳情與精確交集事件皆原 byte 保留。數千 synthetic fixture 收入單一封包；解包後使用其中 ARCHIVE-SCOPE.json 指示重播。完整凍結清單若有引用未公開 raw PNG 或內部輸入，hash 僅為來源綁定，不表示該私人檔隨包。

例行 stdout/stderr、原始 PNG、含本地路徑的場景完整 state 留在私人證據；公開省略清單及封包 ARCHIVE-SCOPE.json 記錄其 hash，不重寫原科學結果。來源比例估計、北面未知與製造修形另見模型 README 與來源審核。
