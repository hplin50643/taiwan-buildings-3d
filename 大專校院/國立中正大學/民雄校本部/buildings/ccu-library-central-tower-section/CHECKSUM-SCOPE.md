# 現行展示與校驗範圍

上方展示使用目前彩色模型的七張 WebP；點圖可看無失真大圖。以 SHA256SUMS 校驗現行檔案，DISPLAY-WEBP.json 記錄各角度原 PNG 的 SHA-256、解碼 RGBA 校驗碼與尺寸。

在暫存目錄保留原始中性場景 scene.blend、model.stl 與 build_appearance.py，按 APPEARANCE.md 重繪七圖，再從此處執行
    python verify_display_webp.py --renders /absolute/rebuild/appearance
（需 Pillow）。校驗重繪與無失真 WebP 的解碼像素；暫存 PNG 不需提交。

原展示 PNG 與相同的舊 README 檔名可在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/adc7499df2ce636fbec8abaafcaeca4b44f6a696/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E6%AD%A3%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ccu-library-central-tower-section)核對。appearance-freeze.json、原中性 previews/ 及歷史審核原件保持不變，舊校驗紀錄不視為本次新校驗。
