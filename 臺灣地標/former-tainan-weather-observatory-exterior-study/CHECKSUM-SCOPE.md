# 現行與歷史校驗

- [現行 SHA-256](SHA256SUMS) 核對現行文件、模型、展示圖、程式及原有檢查；`manifest.json` 另記各檔尺寸及雜湊。根目錄共用 WebP 封面由 `verify_display.py` 檢查。
- [轉檔證據](display/preview-proof.json) 把原始六張 PNG 與無損 WebP 像素逐一對應。安裝 Pillow 後可執行 `python verify_display.py` 驗證。這次只改展示格式與連結；原模型、色材、來源紀錄、數值重建和所有原 QA 不變。
- 下列 PNG 及原檢查清冊是轉檔前固定版本，原圖亦可在隔離目錄依 [重建](REBUILD.md) 重新輸出。原臺南測候所模型仍是來源支持的簡化外觀，不是測繪、現況完整復原或成功試印。

- [previews/entry_detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/entry_detail.png)
- [previews/front.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/front.png)
- [previews/front_elevation.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/front_elevation.png)
- [previews/left_end.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/left_end.png)
- [previews/rear.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/rear.png)
- [previews/top.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/28fef0cf023cdce03d8553bf56ca629797ab62c9/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/former-tainan-weather-observatory-exterior-study/previews/top.png)
