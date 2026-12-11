# 現行及歷史校驗

- [現行 SHA-256](SHA256SUMS) 核驗模型、WebP 和文件。安裝 Pillow 後執行 `python verify_display.py`，可檢查大圖解碼像素、縮圖及模型檔是否相符。在副本重繪後可加 `--check-rendered 目錄` 核對暫存 PNG。
- [轉換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/8ee1cc8a8ead0c2981b577e1179dd2228eb6740e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E8%88%88%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nchu-gym-main-hall-1985-design) 留存十張原 PNG、原說明及當時 QA。凍結清單及 RENDER-BINDING 屬歷史記錄，不應拿原 PNG 位元雜湊核對 WebP。
- [十角度預覽證據](display/preview-proof.json) 記錄繪圖相符的像素雜湊與檔案雜湊。原模型與中性色示意不變；1985 年修訂設計不代表現況或竣工樣貌。未實體試印。
