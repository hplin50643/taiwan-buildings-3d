# 目前模型預覽的 WebP 與校驗

以現在的 3MF、色盤與原生程式，在沒有原 PNG 的暫存資料夾用 Blender 4.3.2 重繪。四張圖解碼後的 RGBA 與[原交付](https://github.com/hplin50643/taiwan-buildings-3d/blob/0cd5d204cc86b521e9bd65d7cc9450c2eb0c3908/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E6%88%90%E5%8A%9F%E6%A0%A1%E5%8D%80/buildings/science-south-high-wing/appearance/README.md)完全一致。展示圖使用 640 px WebP，已換的原尺寸採無損 WebP；尚未替換的原尺寸仍留 PNG，兩者皆以相同像素校驗。幾何、材質與來源限制都沒變。

用 `python appearance/display/verify_display.py` 檢查現行交付；有 Blender 4.3.2 時可加 `--rebuild` 從現行模型獨立重繪。Python 需 Pillow。
