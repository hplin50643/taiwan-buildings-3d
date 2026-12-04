# 現行彩色模型展示圖

十張 WebP 縮圖來自現行彩色模型：獨立用 Blender 4.3.2 重繪，逐張比對 1200×900 RGBA，再縮成 640×480。點圖可開原尺寸 PNG。幾何及材質不變；只在部分上部陽臺板緣補灰，未知側背仍中性，未試印。

[轉換以前的說明和 QA](https://github.com/hplin50643/taiwan-buildings-3d/tree/34e080f5b317c23d4002dfab68a5c7c83ebf7a77/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%95%AC%E6%A5%AD%E6%A0%A1%E5%8D%80/buildings/ching-yeh-first-dormitory)留在原提交。[圖檔與像素校驗](render-proof.json)及[目前檔案校驗](../SHA256SUMS)可分開核對。

重繪時將 `render_color.py`、`color-mesh.npz`、`palette.json` 複製至獨立暫存資料夾，再用 Blender 4.3.2 執行渲染。在裝有 Pillow 的 Python 環境執行 `python display/verify-rendered.py REPLAY_DIR`。
