# 時習大樓展示查核

七張原模型展示的全尺寸 WebP 以解碼 RGBA 逐張核對，640 px 縮圖保留角度及縮放後透明度，不另外修圖。學校和校區頁使用同一張最新版正斜視縮圖，首頁代表使用另一棟，不改。這是展示變更，未改 3MF、STL、OBJ、Blender、色材或工程 QA。

- [現行 SHA-256](DISPLAY-SHA256SUMS) 供目前展示和鎖定模型查核；[像素與來源 SHA-256](DISPLAY-RENDER-PROOF.json) 列出原 PNG、重繪、WebP 對應。需要重新檢查渲染時在隔離目錄用原版 Blender 4.3.2 及與模型一起鎖定的輸入，暫存 PNG 不必提交。
- [原發布檔雜湊](https://github.com/hplin50643/taiwan-buildings-3d/blob/be7f16349c52647f8359eada9ea4d4e86cac0809/大專校院/國立宜蘭大學/神農校總區/buildings/niu-shixi-building/SHA256SUMS) 只用於該固定提交；原 REVEAL 審核及 README 調和歷史快照保留，不當作新 README 或 WebP 的原始簽核。
