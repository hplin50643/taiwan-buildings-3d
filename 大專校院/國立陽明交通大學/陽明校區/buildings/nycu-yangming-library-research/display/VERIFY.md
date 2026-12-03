# 核對現版模型與 WebP

從同一提交取得本模型包，先在模型目錄執行 `sha256sum -c PUBLIC-MODEL-SHA256SUMS`。

用 Blender 4.3.2 開啟 `appearance/scene.blend`，依 [渲染證據](render-proof.json) 各鏡頭的座標、目標與正交尺度重繪。使用原場景 Cycles 48 取樣與 1200×1200 解析度；如果輸出 PNG，只需留在暫存。將重繪檔與同視角無損 WebP 都解碼成 RGBA，依上至下、左至右的 RGBA 位元組計算 SHA-256，兩者都應等於證據中的 `rgba_sha256`。這與檔案本身的 SHA-256 不同，也不校驗有損縮圖的像素。

原 PNG 與歷史 QA 見[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/6017c2664ccf11bff11260311ec638fdda1362ca/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%99%BD%E6%98%8E%E4%BA%A4%E9%80%9A%E5%A4%A7%E5%AD%B8/%E9%99%BD%E6%98%8E%E6%A0%A1%E5%8D%80/buildings/nycu-yangming-library-research/appearance/previews)；不改寫其紀錄。
