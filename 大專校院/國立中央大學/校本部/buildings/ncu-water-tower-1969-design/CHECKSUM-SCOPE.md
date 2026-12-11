# 校驗版本與原檔交付範圍說明

## 現行 WebP 展示版

- [現行 SHA-256](SHA256SUMS) 核對本版模型、公開文件、WebP 及原封存子包的公開檔案位元組。`python verify_display.py` 另核對十組圖檔與解碼像素，需要 Pillow。
- [固定前版](https://github.com/hplin50643/taiwan-buildings-3d/tree/8ee1cc8a8ead0c2981b577e1179dd2228eb6740e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-water-tower-1969-design) 保存當時十張根目錄 PNG、[前版校驗說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/8ee1cc8a8ead0c2981b577e1179dd2228eb6740e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-water-tower-1969-design/CHECKSUM-SCOPE.md) 與[內容相同的舊 README.zh-TW](https://github.com/hplin50643/taiwan-buildings-3d/blob/8ee1cc8a8ead0c2981b577e1179dd2228eb6740e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-water-tower-1969-design/README.zh-TW.md)。`PUBLICATION-SUPPLEMENT-MANIFEST.json`、`FREEZE-MANIFEST.json`、原 PNG SHA 和其他舊 QA 保持原樣，描述當時檔案，不是本版再驗結果。現版像素證據見[圖檔校驗](display/preview-proof.json)。
- [原版子包](original-version/README.md) 現存公開 35 個檔案、其中八張原圖和原 QA 資料均逐位元組保留；歷史校驗表未隨該子包公開。本次未重寫歷史資料，只更換根目錄當前展示。模型與設計色位置保持不變；不是竣工實色、當代調查或試印。

---

## 較早發布補充（歷史原文）

# 校驗版本與原檔交付範圍說明

本說明是追加的發布補充，未修改本機原凍結模型、README、舊校驗表或原 FREEZE-MANIFEST.json。此處未修改凍結原件不表示遠端同名根校驗表仍保留舊 bytes；根表新版取代與巢狀表保留的差異詳見下文。原凍結清單不包含本補充。

現行根目錄 SHA256SUMS 僅核驗其明列的當前檔案，不涵蓋其自身、原 FREEZE-MANIFEST.json 或本次補充。PUBLICATION-SUPPLEMENT-MANIFEST.json 另列原公開交付檔與本說明的 bytes、SHA256 及 Git blob SHA；補充清單本身依 Git commit 識別，不自我循環。

材色、年代、模型範圍與原 QA 限制仍依原文件；本說明不補簽列印性、歷史建成狀態或全實景材色認證。

## 原根校驗表已由新版取代

原 README 所稱「所有原件完整保留」是原件留存範圍，不代表本次公開 payload 含全部歷史原 bytes。原根 `SHA256SUMS`（2789 bytes，SHA256 `1801def012f793acaac19dd1f0e40c0591eb0608a5eb437817d237a4f0967d81`，Git blob `02063d2fc0bdaded0b5641d879521de244bd38d4`）屬舊版本。此次同一路徑交付的是新版校驗表，**不是保留舊表 bytes**。舊表保存在原 Git 歷史與私人完整備份中；本批公開 payload 沒有宣稱包含其完整公開別名。新版表與舊版表的用途及摘要不能互換。

