# 現行及歷史校驗

- [現行 SHA-256](SHA256SUMS) 核驗模型、WebP 和文件。安裝 Pillow 後執行 `python verify_display.py`，可檢查大圖解碼像素、縮圖及模型檔是否相符。在副本重繪後可加 `--check-rendered 目錄` 核對暫存 PNG。
- [轉換前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/d7085bb8f457da68ad8e6ebd34bf0fb0f6d0f273/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-gongjian) 留存十張原彩色 PNG、三張歷史單色預覽、原說明及當時 QA。凍結清單及無文字 QA 屬歷史記錄，不應拿原 PNG 位元雜湊核對 WebP。
- [十角度預覽證據](display/preview-proof.json) 記錄繪圖相符的像素雜湊與檔案雜湊。模型材質不變，只在原件有限區域有補色。未實體試印。
