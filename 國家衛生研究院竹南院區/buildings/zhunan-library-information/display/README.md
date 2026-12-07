# 國衛院竹南院區圖書資訊大樓｜現版模型預覽

點選縮圖可看同一角度的無損 WebP 大圖。

| 模型預覽 | 模型預覽 | 模型預覽 |
| :---: | :---: | :---: |
| [![正面](front-current-640.webp)](front-current.webp)<br>正面斜視 | [![背面](rear-current-640.webp)](rear-current.webp)<br>背面斜視 | [![正立面](elevation-current-640.webp)](elevation-current.webp)<br>正立面 |
| [![頂視](top-current-640.webp)](top-current.webp)<br>頂視 |  |  |

四張圖從既有五材質 Blender 場景重繪，未修改網格、配色或鏡位。模型僅為既有公開外觀的近似，不代表現況紀錄；未獲確認的牆面與屋面維持原有中性色。

[彩色 3MF](../appearance/nhrilib-appearance.3mf) · [可編輯 Blender](../appearance/scene.blend) · [STL](../model.stl) · [OBJ](../model.obj) · [渲染來源](render-proof.json) · [展示校驗表](SHA256SUMS)

[原模型範圍與重建](../README.md) · [原外觀配色與來源界線](../appearance/README.md)。場景與重建資料保留，原彩色 PNG 可在固定提交查閱，技術校驗已改用現行 WebP。

## 校驗與重繪

執行 `python3 verify_display.py`（需 Pillow），核對展示 WebP、模型與發布檔雜湊。需驗證重繪時，先在獨立目錄執行原 Blender 程式，再執行 `python3 verify_display.py --replay <重繪的 appearance 目錄>`；比較四張暫存 PNG 的原始雜湊及解碼 RGBA。不提交暫存 PNG。[固定版本的原圖與渲染證據](render-proof.json)。
