# 原尺寸預覽與校驗

- 這五張 1200 × 1200 WebP 與現行簽核 PNG 的解碼 RGBA 像素相同；五角度均獨立完整重繪，原始 PNG 位元也相同。[逐張證據](display/lossless-proof.json)。
- 在外觀資料夾使用 `sha256sum -c SHA256SUMS`，由主資料夾另執行 `sha256sum -c PUBLIC-MODEL-SHA256SUMS`。使用 Pillow 執行 `python verify_lossless_webp.py --strict-retired` 核對五張大圖；也核對五張舊 PNG 皆不在當前外觀資料夾。
- 圖鑑產生缺漏卡片時，行政大樓使用像素相同的原尺寸正面 WebP。需驗證交付場景時，用 Blender 4.3.2 背景執行 `source/verify_front_webp_scene.py`；它只在暫存目錄重繪並核對原 PNG，接著以未改的原程式重現已簽核的場景驗證報告。不動根資料夾的原單色圖、QA 單色參照、模型或重建包。
- 單色與先前外觀的舊校驗表屬歷史，不用來校驗現行套件。[轉檔以前的完整簽核套件](https://github.com/hplin50643/taiwan-buildings-3d/tree/7f354abd6a5d72f0ff2c8ac1ff2080d2fc9b9288/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-administration) 保留原 PNG 與原校驗資料。請把模型複製到暫存目錄再依原有說明重繪，不覆寫現行簽核。
