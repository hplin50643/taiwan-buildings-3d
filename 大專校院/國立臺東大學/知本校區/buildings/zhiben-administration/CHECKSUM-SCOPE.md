# 校驗版本說明

- [現行 SHA-256](DISPLAY-SHA256SUMS) 適用於目前目錄。執行 `python verify_display.py` 可驗證影像的尺寸、像素與檔案雜湊；加 `--rebuild` 會以 Blender 在暫存目錄重新渲染。縮圖、無損大圖與之前的展示 PNG 均追溯至同一套模型。
- [切換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/166c7ba17b39a0acfeb6fd6ec97d56af46ccb27e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-administration) 保留十張原始展示 PNG、[當時的 SHA256SUMS](https://github.com/hplin50643/taiwan-buildings-3d/blob/166c7ba17b39a0acfeb6fd6ec97d56af46ccb27e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-administration/SHA256SUMS) 與[相同內容的繁中說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/166c7ba17b39a0acfeb6fd6ec97d56af46ccb27e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-administration/README.zh-TW.md)。目前目錄中的原 SHA256SUMS 保留原樣，僅對應這個固定版本，不要用於查核已轉檔的目前目錄。
- `hash-manifest.json` 是較早單色交付的紀錄；`VERSION-2-OBJECT-NAME-ERRATUM.json` 是更早的物件改名事件紀錄，兩者不覆寫、不冒充現行檔案校驗。三張既有單色 `previews/` 與原始驗證資料保留。
- 只保留現有上排兩片格屏的正面局部暖灰。孔壁、孔背與其餘材域沒有新增依據，仍保持中性。未試印。

[返回模型說明](README.md)
