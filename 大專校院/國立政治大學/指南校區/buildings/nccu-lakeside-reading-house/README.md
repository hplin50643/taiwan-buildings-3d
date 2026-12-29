# 國立政治大學｜湖濱悅讀小屋

## 模型預覽


<table width="100%">
<thead>
<tr>
<th width="33.33%" align="center">

模型預覽

</th>
<th width="33.33%" align="center">

模型預覽

</th>
<th width="33.33%" align="center">

模型預覽

</th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/02b32e9ddfc6fd686dc02df4.webp" alt="前右視角" width="240">](display/front.webp)<br>前右視角

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e97fb863c29f3b2de09a0984.webp" alt="後左視角" width="240">](display/rear.webp)<br>後左視角

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/520561ec99be79ee44a2b08b.webp" alt="右立面" width="240">](display/elevation.webp)<br>右立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ce05128c7f0fa194261b06d8.webp" alt="正立面" width="240">](display/side.webp)<br>正立面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a77f1a91d4d644012cbbf1d7.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 本次側端補色（有界構件延伸）

保留原 3,404 面／1,568 頂點及 66 個既有彩面，新增 **16 個完整原三角面**：屋頂薄板左／右／背立邊及右側折板外表面，沿用既有淺灰 `#C5C6BE`。本次重新親看既有[建築師刊載照片](https://www.twarchitect.org.tw/web2015/wp-content/uploads/2022/02/202203a6-3.jpg)，可見小屋右側折板的淺色族；色值仍為近似，左／背立邊僅同構件材料連續性推估，不是新左背照片實證。照片刊於 2022/03，實際攝影日未知，不稱 2026 現況。

僅取完整原垂直平面，未切面、補紋理或新增材界；窗／框／欄杆、屋頂上下面、折板底側、樓梯、後服務牆與基座均保留。沒有切片器或實體試印。`qa-continuous-walls/` 為本版檢查；舊 `qa/`、`qa-fascia-continuation/` 及下方舊說明只代表歷史版本，舊中性範圍僅由本節 16 面更新。

現行重建：`python appearance/source/build_continuous_walls.py`；交換驗證：`python appearance/source/verify_continuous_exchange.py`；五原視角及場景：`blender -b --python appearance/source/render_continuous_walls.py`；回讀：`blender -b --python appearance/source/verify_continuous_scene.py`。原 `build_appearance.py` 僅重建基底色。ZIP 只含模型重建檔，不含第三方參考圖。


## 歷史基底：窗背限域配色（2026-10-22）

[五視角、來源與限制](appearance/README.md) · [表面色3MF](appearance/nccu-lakeside-appearance.3mf) · [可編輯Blender](appearance/scene.blend)


僅正面24窗及右前8窗背64個完整三角採深灰青玻璃外觀代理；其餘3340面、原框、左階側、右後2灣、後、屋頂及基座維持中性。中性意為未確認，不是斷言實物灰色。依建築師2022/03刊小屋實拍，曝光日期未報，不聲稱2026現況或實測色。獨立兩層小屋不是主棟；主棟橘色百葉不套用。原3404面座標、面序、STL及歷史QA不變，不增套數。3MF單網格表面色，非分色封閉體或G-code；未實體試印。第三方照片不分發。


指南校區。公開完成實拍與官方平面外輪廓自建的完整建物外觀近似，不是測繪或BIM。


俯視圖（歷史檔案留存，不作本頁預覽） · 正立面（歷史檔案留存，不作本頁預覽）


## 特徵與範圍

完整獨棟二層閱覽小屋，兩道挑出樓板、連續玻璃窗格、湖側凹退陽臺、開放架高底層、後侧實牆/玻璃入口及外露樓梯，側面斜落折板保留。

又稱湖濱小屋／湖濱閱讀小屋。主館另件，不包含空橋、湖水或景觀樹木。欄杆、窗框加厚為可解析外殼 relief；玻璃用有背板凹窗表達，未虛構室內家具。實際結構尺寸及與基地坡差均為估算。

來源是2019完工後实拍、2022建築師刊物和官方防災資料；表內2021-10-01不是照片拍攝日，PDF建立日2026-03-04也不代表全新照片。沒有用效果圖冒充现况。來源URL、頁碼與特徵見 [sources.json](sources.json)，第三方照片不隨包公开。

## 檔案與列印方向

- [model.stl](model.stl)：毫米，150.0 × 106.0 × 60.8 mm，含底座最長150 mm，各館獨立比例
- [scene.blend](scene.blend)：实际STL匯入之可编辑網格，驗证與STL一致
- [build_model.py](build_model.py)：獨立參數重建；[requirements.txt](requirements.txt)
- [SHA256SUMS](SHA256SUMS)：逐檔SHA；STL SHA-256：30769931f58c5095803700b6462694aa6485b42c6979ca540da8d834d3767320

底座朝下。請先以自己的切片軟體檢視，0.2 mm層高／0.4 mm噴嘴只作參考設定。柱廊、架高底層、外挑樓板、凹窗頂與格柵需要按設備評估支撐和橋接。窗框及欄杆已加厚，但數位檢查不保證任何材料或切片設定可印。

## Fail-closed數位檢查

Python執行build_model.py；Blender背景執行render_preview.py；再用Python依序執行validate_model.py、check_contour_validity.py及check_thin_features.py，任何非零退出即停止交付。

[validation.json](validation.json) 全部checks為true：原始二進位STL法向、繞序、水密、每邊兩面、單環vertex links、單一連通表面且無封閉内腔壳、正體積、150 mm限制、獨立重建SHA及Blend幾何一致。

[contour-validity-check.json](contour-validity-check.json)：0.2 mm层距、起始z=0.071mm，共304層；degree2閉合，每個Polygon與組合Polygon均有效，不修補invalid。

[thin-feature-check.json](thin-feature-check.json)：canonical邊內插、1 mm取樣、0.8 mm參考寬度opening，最大面積損失0.06029%，超過1%共有0層。這是窄特徵篩檢，不是全面最小壁厚或實際工具路徑。

未做Cura/Prusa實際切片或實體試印；全校建物尚未完成。

[現行展示圖與渲染校驗](display/README.md) · [原工程檔與舊校驗對應版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/62e4ad666ee428f5eb49d2f92a001438856b201e/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E6%8C%87%E5%8D%97%E6%A0%A1%E5%8D%80/buildings/nccu-lakeside-reading-house/README.md)

原彩色 PNG、原校驗表及重繪紀錄可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/7412402e81df010769f4d6503379882bea076565/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E6%8C%87%E5%8D%97%E6%A0%A1%E5%8D%80/buildings/nccu-lakeside-reading-house)追溯。現行大圖以[像素對照表](display/archive-png.json)校驗；只檢查交付 WebP 時執行 `python display/verify_webp.py`（需 Pillow）。如需重做，在獨立工作目錄執行現行渲染器，再指定 `--replay-root /path/to/replay` 比對尺寸與解碼像素。生成的 PNG 僅是中間檔，不放回現行庫。
