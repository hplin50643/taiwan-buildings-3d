# 宜蘭大學經德大樓：有限窗背外觀層

外觀層沿用現行補色：230 個教室窗背面與 66 個格柵凸網正面著色，其餘 13,810 面維持中性。未改模型幾何，非整棟彩色復原。 玻璃為不透明代理色，不是現況色彩量測。

舊版窗背配色的來源：作者原圖 photo-8 可辨連續教室窗、灰帶與白柱；但原有 opaque 大三角面沒有相應材質邊界，因此不塗灰帶／白柱。photo-1/12 所見開廊不能當成玻璃；+X、內院、其餘立面與屋頂均不套用本窗色。照片拍攝年代未證，不稱 2021、2010 或 2026 實拍；文章發表年不是拍攝年。既有中庭棚及全部近似幾何不變。

- [可編輯 Blend](scene.blend)、[三材質 3MF](niu-jingde-building-appearance.3mf)
- [材質表](palette.json)、[逐面對照](face-materials.json)
- [來源](SOURCES.md)、[權利](LICENSE-NOTICE.md)

## 模型預覽

| 視角 | 視角 | 視角 |
| :---: | :---: | :---: |
| [<img src="display/front-640.webp" alt="正面" width="240">](display/front.webp)<br>正面 | [<img src="display/rear-640.webp" alt="背面" width="240">](display/rear.webp)<br>背面 | [<img src="display/elevation-640.webp" alt="立面" width="240">](display/elevation.webp)<br>立面 |
| [<img src="display/side-640.webp" alt="側面" width="240">](display/side.webp)<br>側面 | [<img src="display/top-640.webp" alt="頂面" width="240">](display/top.webp)<br>頂面 |  |

舊版窗背選面說明：原 STL bytes、三角面順序、每個頂點座標保持不變；native polygon IDs 已用精確三頂點集合雙射轉為 canonical STL IDs。選取必須全 3 頂點位於 y=-61.9 有限矩形且朝 -Y，總面積 1986.98958182 mm²。沒有 centroid 裁切、細分、加厚或新幾何。最高列 x=2 的下窗保留既有 4 面。

## 重建
將原 model.stl 放在 appearance 的上一層。Python 安裝 source/requirements.txt，順序執行 source/build_appearance.py、source/verify_exchange.py、source/verify_material_boundaries.py；Blender 4.3.2 執行 source/render_appearance.py、source/verify_scene.py。5 張圖均來自真實面材質，無貼圖補畫。交換與存讀驗證不代表切片或實體試印；原近似背面、屋頂、內部幾何的不確定性仍在。


## 2026-11-13 有限外觀修正｜模型交付版

原完整66面凸網正面0→新2淺灰白磚背景#CECEC2/.78，原230玻璃、13810其他中性及原兩材值保持；14106面幾何/面序不改。三角全頂點及sharededge解析面核對、原3豎3橫條union全三角支承，未切界。網孔背面/內側/外框/其他層不擴色；孔格數、比例、底緣非實測，照片日期未知。

模型、材質、原生視角圖與必要重建程式沿用完成候選，未改幾何或新切材界，不代表全館精確復色、現況或實體試印通過。原來源年代、工程與列印限制仍適用，舊說明與審核僅屬各自版本，本段更新上述局部範圍。

重建 ZIP 沿用既有封存，內含當時的說明、模型輸入與腳本。生成的 PNG 只作重建中間檔。

現行五張 WebP 大圖與最新模型重繪的原 PNG 像素一致，640 像素縮圖供 README 使用。可用本目錄的 [SHA256SUMS](SHA256SUMS) 校驗，並查閱[重繪比對紀錄](display/render-proof.json)。[原展示 PNG](https://github.com/hplin50643/taiwan-buildings-3d/tree/149feee49076a1a79165324a62f3cef9ac5ca947/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%AE%9C%E8%98%AD%E5%A4%A7%E5%AD%B8/%E7%A5%9E%E8%BE%B2%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/niu-jingde-building/appearance/previews) 與[初版窗背校驗表](https://github.com/hplin50643/taiwan-buildings-3d/tree/b074023f3948a2f0000d6b5041b04f297996ef62/%E5%9C%8B%E7%AB%8B%E5%AE%9C%E8%98%AD%E5%A4%A7%E5%AD%B8/%E7%A5%9E%E8%BE%B2%E6%A0%A1%E7%B8%BD%E5%8D%80/buildings/niu-jingde-building/appearance) 仍可在固定版本追溯。
