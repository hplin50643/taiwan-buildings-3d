# 現行及歷史校驗

- [現行 SHA-256](SHA256SUMS) 核驗模型、文件與 WebP；`python verify_render_bindings.py` 核對無損 WebP 的像素、原始繪圖與相機紀錄。加 `--check-rendered` 可驗證在副本中依 [重建步驟](REBUILD.md) 生成的暫存 PNG。
- [切換 WebP 前的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/89d87b9ad7cb04a38a887ed0ce030bf0255f9783/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8D%97%E5%A4%A7%E5%AD%B8/%E5%BA%9C%E5%9F%8E%E6%A0%A1%E5%8D%80/buildings/nutn-centenary-bell-tower) 可查原六張 PNG 及當時校驗；`RENDER-BINDING-QA.json` 、`SOURCE-VISUAL-QA.json` 與各原始 `.render.json` 保留歷史證據，現行檔案不假冒歷史 PNG 位元。
- [預覽轉換證據](display/preview-proof.json) 保留原 PNG 檔案雜湊、RGBA 像素雜湊、WebP 和縮圖檔案雜湊，含來源、相機及尺寸。
- 模型原件不變；沒有修改已推估的三柱配置、鐘體、旋梯或後側簡化。未實體試印。

[返回模型說明](README.md)
