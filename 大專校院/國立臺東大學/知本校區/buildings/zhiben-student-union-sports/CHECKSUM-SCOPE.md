# 校驗版本說明

- [現行 SHA-256](DISPLAY-SHA256SUMS) 適用於目前目錄。執行 `python verify_display.py` 可驗證影像的尺寸、像素與檔案雜湊；加 `--rebuild` 會以 Blender 在暫存目錄重新渲染。縮圖、無損大圖與之前的展示 PNG 均追溯至同一套模型。
- [切換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/ea3937ee50f6a24301c3a159a79279b3a403ea39/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-student-union-sports) 保留十張原始展示 PNG、[當時的 SHA256SUMS](https://github.com/hplin50643/taiwan-buildings-3d/blob/ea3937ee50f6a24301c3a159a79279b3a403ea39/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-student-union-sports/SHA256SUMS) 與[相同內容的繁中說明](https://github.com/hplin50643/taiwan-buildings-3d/blob/ea3937ee50f6a24301c3a159a79279b3a403ea39/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-student-union-sports/README.zh-TW.md)。目前目錄中的原 SHA256SUMS 保留原樣，僅對應這個固定版本，不要用於查核已轉檔的目前目錄。
- [名稱勘誤證據](https://github.com/hplin50643/taiwan-buildings-3d/blob/ea3937ee50f6a24301c3a159a79279b3a403ea39/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E6%9D%B1%E5%A4%A7%E5%AD%B8/%E7%9F%A5%E6%9C%AC%E6%A0%A1%E5%8D%80/buildings/zhiben-student-union-sports/VERSION-2-OBJECT-NAME-ERRATUM.json) 中的兩份 README 雜湊也屬固定版本，3MF 與 Blender 字節未因展示圖更新而改動。
- `hash-manifest.json` 是較早單色交付的紀錄，保留原樣，不冒充現行檔案校驗。三張既有單色 `previews/` 與原始驗證資料保留。
- 現有配色僅限低館上檐的 2 個正面灰色三角面；綠化斜屋、Y 柱、窗牆及其他 1,692 面仍為中性。未試印。

[返回模型說明](README.md)
