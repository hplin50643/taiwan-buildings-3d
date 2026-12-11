# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS) 覆蓋當前模型、展示 WebP、技術證據與文件。`python verify_display.py` 核對十個角度、模型雜湊與無損解碼像素（需要 Pillow）。
- [轉換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%85%83%E6%99%BA%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/yzu-building5-library-extension) 保留十張當時的 PNG 及各自相同的[原 README.zh-TW](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%85%83%E6%99%BA%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/yzu-building5-library-extension/README.zh-TW.md)。舊 `NO-TEXT-QA.json`、`UPPER-HANGER-DELIVERY-QA.json` 等 PNG 雜湊照錄原驗證時間，不可用來核驗現行 WebP；請見[新版預覽校驗](display/preview-proof.json)。
- `previews/` 七張工程證據、原 PV 模型 [Blender](ORIGINAL-SOURCE-GAP-scene.blend) 和[原說明](ORIGINAL-SOURCE-GAP-README.md)，以及 `qa/upper-hanger-previous/` 全部保持原始位元組，不是本次 WebP 替換範圍。原始照片不隨包公開。

## 上次上吊柱驗證範圍（保留）

UPPER-HANGER：16原面/8完整域新增，2→18色／19104中性／19122tri。原兩palette與未選indices全保持，新index2，0混域。原無OBJ；原PV-aware/2024證據與ORIGINAL-SOURCE-GAP/工程previews完整保留，非否定舊版PV。SOURCEpending固定，歷史qa/manifest不是本次核驗；最終獨審採work精確相對路徑hash。