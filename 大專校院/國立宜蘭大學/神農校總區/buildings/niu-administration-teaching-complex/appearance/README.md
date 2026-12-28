# 國立宜蘭大學｜綜合行政教學大樓局部補色

現行外觀包含 54 個窗背面與 257 個前牆及局部窗上斜口的石板色面，其餘 6,343 面維持中性。此為局部補色，並非整棟實景復原。

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背面" width="240">](display/rear.webp)<br>背面 | [<img src="display/elevation-640.webp" alt="立面" width="240">](display/elevation.webp)<br>立面 |
| [<img src="display/side-640.webp" alt="側面" width="240">](display/side.webp)<br>側面 | [<img src="display/top-640.webp" alt="頂面" width="240">](display/top.webp)<br>頂面 |  |

[彩色 3MF](niu-administration-teaching-complex-appearance.3mf) · [可編輯 Blend](scene.blend) · [原始 STL](../model.stl) · [材質表](palette.json) · [逐面對照](face-materials.json)

## 模型範圍

現行版本保留 6,654 個原三角面。最高排左首窗的上斜凹口兩個三角面（3979、3982）沿用前牆石板色，其餘 6,652 面的材質指派與前版相同。玻璃為不透明代理色。其他立面、樓梯塔、屋頂與中庭沿用原近似幾何；未量測實景色彩，也未做實體試印。

依建築師公開照片，局部窗上斜口與鄰接石板屬同材質族群，並非漆號或尺寸量測。原照片拍攝日不明。詳見[資料來源](SOURCES.md)與[權利說明](LICENSE-NOTICE.md)。

## 重建與校驗

在本目錄以 Blender 4.3.2 執行 `blender -b --python source/rebuild_reveal.py -- source/baseline /path/to/new/output`。腳本會先檢查原始輸入 SHA，再依既有幾何重建局部補色。不要以原資料夾作輸出。

五張大圖已和最新 3MF 重新渲染的 PNG 做逐像素校驗；README 載入 640 像素 WebP 縮圖。見[重繪比對](display/render-proof.json)、[現行公開版清單](COLOR-RELEASE-MANIFEST.json)、[SHA256SUMS](SHA256SUMS)與[本版數位查核](qa/product-numeric-validation.json)。原圖及先前版本的說明仍可從[歷史提交](https://github.com/hplin50643/taiwan-buildings-3d/tree/167f181231ac919ed1d51d45e5724dc68a483ca1/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%AE%9C%E8%98%AD%E5%A4%A7%E5%AD%B8/%E7%A5%9E%E8%BE%B2%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/niu-administration-teaching-complex/appearance)追溯。
