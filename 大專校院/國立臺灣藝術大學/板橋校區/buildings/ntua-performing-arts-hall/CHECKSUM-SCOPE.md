# 校驗版本說明：現行 WebP 與歷史交付

- [現行 SHA-256](SHA256SUMS) 校驗目前交付檔案；[影像來源與像素校驗](display/preview-proof.json) 記錄各格式的雜湊及原始 PNG／無損 WebP 相同的解碼 RGBA。
- 執行 python verify_display.py 可校驗現行影像；加 --rebuild 會在暫存目錄產生 PNG，只比對尺寸與像素。STL、3MF、Blender 場景、幾何與材質未更動。
- [改版前固定快照](https://github.com/hplin50643/taiwan-buildings-3d/tree/f4ea9671fd6f323f39889a8bb6701ec0d08c2bdf/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E8%97%9D%E8%A1%93%E5%A4%A7%E5%AD%B8/%E6%9D%BF%E6%A9%8B%E6%A0%A1%E5%8D%80/buildings/ntua-performing-arts-hall) 留存原十張展示 PNG、重複繁中 README 及其位元組。[原發布補充清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/f4ea9671fd6f323f39889a8bb6701ec0d08c2bdf/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E8%97%9D%E8%A1%93%E5%A4%A7%E5%AD%B8/%E6%9D%BF%E6%A9%8B%E6%A0%A1%E5%8D%80/buildings/ntua-performing-arts-hall/PUBLICATION-SUPPLEMENT-MANIFEST.json)、FREEZE-MANIFEST.json 與原 QA 都是歷史記錄，不用來校驗此版展示。[早期獨立彩色 QA 對應快照](https://github.com/hplin50643/taiwan-buildings-3d/tree/3e7fedbfb01ced7061c7ceaf134a669ce99ca9a7/%E5%9C%8B%E7%AB%8B%E8%87%BA%E7%81%A3%E8%97%9D%E8%A1%93%E5%A4%A7%E5%AD%B8/%E6%9D%BF%E6%A9%8B%E6%A0%A1%E5%8D%80/buildings/ntua-performing-arts-hall) 留存另 12 筆舊版本成品；原單色 QA PNG 與 SHA256SUMS.txt 保持原樣。
- 材色仍限正面三條彎槽，其他為中性；未試印。

[返回模型說明](README.md)
