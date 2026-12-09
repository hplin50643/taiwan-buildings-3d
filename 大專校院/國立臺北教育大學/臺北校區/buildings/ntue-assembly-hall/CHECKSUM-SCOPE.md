# 現行展示與歷史校驗

[SHA256SUMS](SHA256SUMS) 核對現在的公開檔案；[DISPLAY-WEBP.json](DISPLAY-WEBP.json) 記錄原 PNG、解碼 RGBA、全尺寸無失真 WebP 與縮圖校驗碼。保留現行原生模型、幾何、既有續色與技術驗證；低坡壓頂為同材質延伸推估，未測量或認證現況。

複製 scene.blend、model.stl、build_appearance.py 到暫存目錄，使用 Blender 4.3.2 執行：

    blender -b -t 1 --python-exit-code 1 -P build_appearance.py
    python /path/to/verify_display_webp.py --renders /path/to/rebuild/appearance

需 Pillow；中間 PNG 不須放入主分支。原工程 PNG、歷史比對圖及 QA 原位保留。[轉檔前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/ef1cc2ccd6225e54843eb44e87a9d8ddb7a8116d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-assembly-hall)可核對上一版圖檔、兩份 README 與當時的 SHA-256 表。COPING-FREEZE-MANIFEST 保留壓頂修正審核時的 63 筆記錄，其中 README.md 與 SHA256SUMS 在轉檔前已與該凍結摘要不同；其餘 61 筆與轉檔前檔案相符。appearance-freeze 名冊及 appearance-review 屬更早的側背續色，不是現行檔的校驗表。不覆寫舊資料，不以新圖取代舊審核證據，也不另稱工程認證或試印。
