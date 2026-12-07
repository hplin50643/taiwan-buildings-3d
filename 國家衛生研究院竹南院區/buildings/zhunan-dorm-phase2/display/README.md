# 國衛院竹南院區二期單人宿舍｜WebP 展示

## 模型預覽

四個原視角均從同一現行六材質 Blender 場景重繪。點縮圖觀看無失真 WebP，同角度與原 PNG 逐像素相同。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![正面](front-current-640.webp)](front-current.webp)<br>正面斜視 | [![背面](rear-current-640.webp)](rear-current.webp)<br>背面斜視 | [![正立面](elevation-current-640.webp)](elevation-current.webp)<br>正立面 |
| [![頂視](top-current-640.webp)](top-current.webp)<br>頂視 |  |  |

[模型和原工程說明](../README.md) · [現行 Blender](../appearance/scene.blend) · [現行 3MF](../appearance/nhridorm2-appearance.3mf) · [STL](../model.stl) · [OBJ](../model.obj)

既有公開外觀模型，不是實測復刻。幾何與材色均未變更；照片未能辨識的側、背與屋面依舊為中性色。未重建室內，未實際試印。工程模型與歷史重建紀錄保持不變；現行說明改用同一組 WebP，本頁另附[展示校驗](DISPLAY-SHA256SUMS)及[渲染證明](render-proof.json)。

## 校驗與重繪

執行 `python3 verify_display.py`（需 Pillow），核對展示 WebP、模型與發布檔雜湊。需驗證重繪時，先在獨立目錄執行原 Blender 程式，再執行 `python3 verify_display.py --replay <重繪的 appearance 目錄>`；比較四張暫存 PNG 的原始雜湊及解碼 RGBA。不提交暫存 PNG。[固定版本的原圖與渲染證據](render-proof.json)。
