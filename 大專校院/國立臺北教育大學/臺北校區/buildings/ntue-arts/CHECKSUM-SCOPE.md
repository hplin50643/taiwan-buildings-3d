# 現行展示與歷史校驗

[SHA256SUMS](SHA256SUMS) 核對當前公開檔案；[DISPLAY-WEBP.json](DISPLAY-WEBP.json) 記錄原 PNG 檔與 RGBA 像素、全尺寸無失真 WebP 和縮圖校驗碼。原生場景、列印檔、材質和 QA 均未變更；曲窗框帶續色屬同材質推估，主翼與未核實區保留中性。

複製 scene.blend、model.stl、build_appearance.py 到暫存目錄，使用 Blender 4.3.2 執行：

    blender -b -t 1 --python-exit-code 1 -P build_appearance.py
    python /path/to/verify_display_webp.py --renders /path/to/rebuild/appearance

需 Pillow；重繪的中間 PNG 不須放入主分支。工程 PNG 與前版對照屬 QA，保留原位。原 README-RECONCILIATION、REVEAL、appearance-freeze、BASELINE-CHECKSUM-AUDIT 紀錄保留歷史作用域；其原 README／校驗表／PNG 請依[轉檔前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/8c5f6858b5e764b6788d9900a15ed9652ee975a2/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E6%95%99%E8%82%B2%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntue-arts)及該版校驗範圍核對，不拿舊摘要校驗現行檔案。未重新簽核、試印或做工程驗證。
