# 彩色展示校驗

網頁顯示同一現行 v2 彩色模型的七個視角。全尺寸 WebP 無失真，解碼 RGBA 與原 PNG 相同；瀏覽縮圖較小，保留透明度。未修改任何模型幾何、材色或原始 Blender／STL／3MF，不證明完整背面測繪或實體試印。

- [現行檔案雜湊](SHA256SUMS)與[展示來源、尺寸和 RGBA 雜湊](DISPLAY-PROOF.json)僅用於當前 WebP 與不變的模型。
- [原 v2 凍結清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/a7f5fc3b0bed5fc0a062d30c97ee826cc1c0e597/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E6%AD%A3%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ccu-administration-complex/appearance-freeze.json)、[原圖 QA](https://github.com/hplin50643/taiwan-buildings-3d/blob/a7f5fc3b0bed5fc0a062d30c97ee826cc1c0e597/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E6%AD%A3%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ccu-administration-complex/appearance-review-v2/visual-review.json)和[原發布圖集](https://github.com/hplin50643/taiwan-buildings-3d/blob/a7f5fc3b0bed5fc0a062d30c97ee826cc1c0e597/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E6%AD%A3%E5%A4%A7%E5%AD%B8/%E6%B0%91%E9%9B%84%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ccu-administration-complex/README.md)用固定舊版核對。repo 中保留的原凍結清單與原 QA 不改，不以本次 WebP 充當歷史 PNG 的檔案雜湊。

驗證現行 WebP（需 Pillow）：

```sh
python verify_display_webp.py
```

若要獨立重繪，用新的暫存目錄，不在原模型資料夾執行會產生資料的 Blender 指令。在模型資料夾執行：

```sh
work="$(mktemp -d)"
cp scene.blend model.stl build_appearance.py "$work/"
blender -b -t 1 --python-exit-code 1 -P "$work/build_appearance.py"
python verify_display_webp.py --rerender "$work"
```

這會依相同場景與視角重繪，校驗解碼像素，不要求 PNG 容器的壓縮位元組一致。
