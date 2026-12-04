# 現行彩色模型展示圖

十張 WebP 縮圖來自現行台達大樓彩色網格。用 Blender 4.3.2 隔離重繪，逐張核對 1200×900 RGBA 像素，再縮成 640×480。點圖可開原尺寸圖。總覽、背側、正面、背面、西側與東側的放大圖已採無失真 WebP；頂面和三張細節暫用 PNG。舊單色圖是歷史資料，不是最新補色版。

模型保持 1,378 三角面，只 12 面有局部材色，其他面維持中性。未驗證全棟材色、未實體試印。模型與圖檔校驗見 [render-proof.json](render-proof.json) 及 [SHA256SUMS](../SHA256SUMS)。
[轉換前的 README 與固定 QA](https://github.com/hplin50643/taiwan-buildings-3d/tree/bb136aa2ed832acc0c73d8c3a3486b9c8d4d428f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%8D%97%E7%A7%91%E6%A0%A1%E5%8D%80/buildings/delta-building)留在原提交；目前只有一份正式模型說明。

若要重繪核對，將 `render_color.py`、`color-mesh.npz`、`palette.json` 複製至獨立暫存資料夾，使用 Blender 4.3.2 執行 `render_color.py`。在已安裝 Pillow 的 Python 環境執行 `python display/verify-rendered.py REPLAY_DIR`。
