# 現版彩色預覽與校驗

以現版原生模型資料、色盤和渲染程式 在沒有原 PNG 的目錄重繪，十張解碼 RGBA 與[原交付](https://github.com/hplin50643/taiwan-buildings-3d/tree/c92b032149c594f99483507dbee31be4b97fa476/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%85%89%E5%BE%A9%E6%A0%A1%E5%8D%80/buildings/wei-nong-building)完全一致，未變更模型或材質。640 px WebP 為展示用，原尺寸 WebP 採無損。暫未移轉的原尺寸圖仍由原 PNG 提供，並採相同像素校驗。歷史 QA 及來源雜湊不改寫。

`python display/verify_render.py` 檢查已交付圖與模型來源；安裝 Pillow 並有 Blender 4.3.2 時，可用 `python display/verify_render.py --rebuild` 在暫存目錄獨立重繪並驗像素。
原 `RENDER-BINDING.json` 記錄加字舊版，模型網格相同，但不是目前無疊字圖的雜湊；目前使用 `NO-TEXT-QA.json` 和本頁校驗。
