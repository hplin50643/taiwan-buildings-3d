# 現行與歷史校驗範圍

- [現行 SHA-256](DISPLAY-SHA256SUMS) 適用於目前目錄。執行 `python verify_display.py` 比對影像尺寸、檔案與像素；加 `--rebuild` 會用 Blender 在暫存目錄重繪。
- [切換 WebP 前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/d00279d662ef9c731f64644b22c11f6d748a3b28/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-humanities-plaza-complex) 保留本次替換的十張原 PNG、[當時的 SHA256SUMS](https://github.com/hplin50643/taiwan-buildings-3d/blob/d00279d662ef9c731f64644b22c11f6d748a3b28/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-humanities-plaza-complex/SHA256SUMS) 與[原版說明及原先的格式勘誤](https://github.com/hplin50643/taiwan-buildings-3d/blob/d00279d662ef9c731f64644b22c11f6d748a3b28/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-humanities-plaza-complex/README.md)。目前存放的原 SHA256SUMS 與含舊路徑的 `LANDING-LEFT-RETURN-*` QA 記錄不改內容，只對應轉圖前或自身注明的固定版本。
- [左短返補色校驗證據](https://github.com/hplin50643/taiwan-buildings-3d/blob/d00279d662ef9c731f64644b22c11f6d748a3b28/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-humanities-plaza-complex/LANDING-LEFT-RETURN-DELIVERY-QA.json) 定義 4 新面／2 完整域、4 原有配色面，合計 8 面着色、4,734 面中性、4,742 原面；兩個原色票保持。未增加混材域。歷史 `qa/landing-left-return-previous` 及早期 `FREEZE-MANIFEST.json` 維持原樣，不用於驗本次影像。
- 首頁、學校、校區共用代表 WebP 與最新版 `preview.png` 產生的 640px 縮圖逐位元組相同；只修正代表圖登錄對舊單色圖的指向，代表模型、角度和線上圖片未變。
- 原 STL、3MF、Blender、工程別名及重建腳本未改，本模型無 OBJ。未公開私人照片、未實體列印、未驗多料切片。

[返回模型說明](README.md)
