# 校驗版本說明

- [現行 SHA-256](DISPLAY-SHA256SUMS) 適用於目前目錄。執行 `python verify_display.py` 可驗證影像的尺寸、像素與檔案雜湊；加 `--rebuild` 會以 Blender 在暫存目錄重新渲染。縮圖、無損大圖與之前的展示 PNG 均追溯至同一套模型。
- [切換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/4761150f4c722a2f924c2053d52f2cdf35c7879d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-jinsin-academy-main) 保留十張原始展示 PNG、[當時的 SHA256SUMS](https://github.com/hplin50643/taiwan-buildings-3d/blob/4761150f4c722a2f924c2053d52f2cdf35c7879d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-jinsin-academy-main/SHA256SUMS) 與[相同內容的繁中說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/4761150f4c722a2f924c2053d52f2cdf35c7879d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-jinsin-academy-main/README.zh-TW.md)。目前目錄中的原 SHA256SUMS 保留原樣，僅對應這個固定版本，不要用於查核已轉檔的目前目錄。
- `hash-manifest.json` 是較早單色交付的紀錄；`VERSION-2-OBJECT-NAME-ERRATUM.json` 是既有物件改名紀錄。兩者均保留原樣，不冒充現行檔案校驗。三張既有單色 `previews/` 與原始驗證資料保留。
- 現有配色只涵蓋兩道前屋坡，共 6 個原有灰金屬色三角面；後坡及其餘 3,038 面仍為中性。未試印。

[返回模型說明](README.md)
