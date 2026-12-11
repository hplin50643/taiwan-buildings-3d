# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS) 核對本次展示、模型及現行 QA 文件；根目錄共用封面由 `verify_display.py` 額外核對。
- 安裝 Pillow 後執行 `python verify_display.py`，比對完整 WebP 的解碼像素、縮圖、模型及圖檔證據雜湊。此版只更新圖檔與連結；原 2,781 頂點、5,558 面及 993 個由中性色改色的原面不變，不是精測或實際試印。
- [轉檔證據](display/preview-proof.json) 綁定原圖與新圖的雜湊。原 DELIVERY-QA 是當時本機審查紀錄，不是發布回執；其 PNG 校驗對應下列固定歷史檔。原 SHA256SUMS.txt、FREEZE-MANIFEST.json、PUBLICATION-SUPPLEMENT-MANIFEST.json 與更早獨立報告也保持原樣，不重認證為本版測試。
- 來源原圖、來源 HTML、私人比對工作檔、日誌與 Blender 備份不在模型包。原圖非貼圖、不隨模型分享。共用材料用語與原說明範圍不變。

## 轉檔前 PNG（固定版本）

- [back.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/back.png)
- [east.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/east.png)
- [entry-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/entry-detail.png)
- [facade-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/facade-detail.png)
- [front.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/front.png)
- [preview.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/preview.png)
- [rear.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/rear.png)
- [roof-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/roof-detail.png)
- [top.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/top.png)
- [west.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/palace-museum-north-model/west.png)
