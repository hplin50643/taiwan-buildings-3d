# 國立政治大學｜達賢圖書館主棟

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

[<img src="../../../../../docs/display/table-thumbnails/af414afec777f0f82a19a741.webp" alt="湖側與遮陽板" width="240">](display/rear.webp)<br>湖側與遮陽板

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7f9924b2b68f02af16730b56.webp" alt="入口側" width="240">](display/front.webp)<br>入口側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a86bb8e6e82ffb40586df16b.webp" alt="右立面" width="240">](display/elevation.webp)<br>右立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/e8e4bcbfa56183124c372a77.webp" alt="正立面" width="240">](display/side.webp)<br>正立面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/afd971c5457e37b2d1781428.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 本次同構件多面補色

保留原 7,246 面／3,295 頂點與 244 既有彩面，新增 **46 個原完整三角面**：上層湖側直段兩端遮陽板 38 面延用既有棕色 `#98633D`，已上色的中央上層入口斜屏風側返 8 面延用暖灰 `#B4B1A4`。僅限原板件幾何範圍，不新增材界；橫向梁、斜湖面／其他側面的遮陽板、下層、鄰屏、屋頂與基座保留。**新增範圍是同排及同構件材質連續性推估，未取得新增背側照片佐證；不是全館精確配色或 2026 現況核實。**

原圖已辨識為後方達賢主樓，不將前方湖濱小屋的玻璃與淺色板移植。原刊物 2022/03 日期非拍攝日，色值非測色且棕色不等於確認材質成分。未切片器或實體試印。

本版檢查在 `qa-continuous-walls/`；原 `qa/`、`qa-panel-continuation/` 與下方舊說明為歷史資料，舊未染範圍僅由上列 46 面更新。現行重建：`python appearance/source/build_continuous_walls.py`；交換：`python appearance/source/verify_continuous_exchange.py`；五原視角／場景：`blender -b --python appearance/source/render_continuous_walls.py`；場景讀回：`blender -b --python appearance/source/verify_continuous_scene.py`。歷史 `build_appearance.py` 只生成基底色。來源 ZIP 不含第三方照片。


## 歷史基底：湖側上層直段遮陽板限域配色（2026-10-22）

[五視角、來源與限制](appearance/README.md) · [彩色3MF](appearance/nccu-seetoo-appearance.3mf) · [可編輯Blender](appearance/scene.blend)


僅主館湖側直段上層中央12板、240完整三角面採觀察棕色表面proxy；不確稱木材。橫向梁、兩端角板、斜面、其他立面及下層保持中性。中性表示未確認，不代表實物灰色。依建築師2022/03刊實拍，曝光日未報，不稱2026現況或實測RGB。原7246面座標/面序/STL/歷史QA不變，不增套數。非分色封閉體或G-code，未實體試印；第三方照片不分發。


指南校區。公開完成實拍與官方平面外輪廓自建的完整建物外觀近似，不是測繪或BIM。


俯視圖（歷史檔案留存，不作本頁預覽） · 正立面（歷史檔案留存，不作本頁預覽）


## 特徵與範圍

完整主棟外輪廓包含湖側大斜角、正面兩層高傾斜混凝土屏板、中間玻璃帶、側/湖面雙層遮陽格柵、側入口柱廊與下層露臺。

僅建主棟，不把獨棟湖濱悅讀小屋或連接空橋算入本件。室內多層書牆與中庭不在外觀模型範圍；屋頂已蓋住，沒有擅自開成露天院落。最內側遮陽、屋頂採光窗採外輪廓近似，沒有精密窗構或細部設備測繪。

來源是2019完工後实拍、2022建築師刊物和官方防災資料；表內2021-10-01不是照片拍攝日，PDF建立日2026-03-04也不代表全新照片。沒有用效果圖冒充现况。來源URL、頁碼與特徵見 [sources.json](sources.json)，第三方照片不隨包公开。

## 檔案與列印方向

- [model.stl](model.stl)：毫米，150.0 × 132.0 × 71.5 mm，含底座最長150 mm，各館獨立比例
- [scene.blend](scene.blend)：实际STL匯入之可编辑網格，驗证與STL一致
- [build_model.py](build_model.py)：獨立參數重建；[requirements.txt](requirements.txt)
- [SHA256SUMS](SHA256SUMS)：逐檔SHA；STL SHA-256：a0e21a20d4e7b24b256ebdd70d1fd4f954b3e0beec129cff795a68ef50d9987a

底座朝下。請先以自己的切片軟體檢視，0.2 mm層高／0.4 mm噴嘴只作參考設定。柱廊、架高底層、外挑樓板、凹窗頂與格柵需要按設備評估支撐和橋接。窗框及欄杆已加厚，但數位檢查不保證任何材料或切片設定可印。

## Fail-closed數位檢查

Python執行build_model.py；Blender背景執行render_preview.py；再用Python依序執行validate_model.py、check_contour_validity.py及check_thin_features.py，任何非零退出即停止交付。

[validation.json](validation.json) 全部checks為true：原始二進位STL法向、繞序、水密、每邊兩面、單環vertex links、單一連通表面且無封閉内腔壳、正體積、150 mm限制、獨立重建SHA及Blend幾何一致。

[contour-validity-check.json](contour-validity-check.json)：0.2 mm层距、起始z=0.071mm，共358層；degree2閉合，每個Polygon與組合Polygon均有效，不修補invalid。

[thin-feature-check.json](thin-feature-check.json)：canonical邊內插、1 mm取樣、0.8 mm參考寬度opening，最大面積損失0.23231%，超過1%共有0層。這是窄特徵篩檢，不是全面最小壁厚或實際工具路徑。

未做Cura/Prusa實際切片或實體試印；全校建物尚未完成。

[現行展示圖與渲染校驗](display/README.md) · [原工程檔與舊校驗對應版本](https://github.com/hplin50643/taiwan-buildings-3d/blob/43a9876a0b02cd1de15eb1b52cc8a3d332c909f9/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E6%8C%87%E5%8D%97%E6%A0%A1%E5%8D%80/buildings/nccu-seetoo-library/README.md)

原彩色 PNG、原校驗表及重繪紀錄可從[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/7412402e81df010769f4d6503379882bea076565/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%94%BF%E6%B2%BB%E5%A4%A7%E5%AD%B8/%E6%8C%87%E5%8D%97%E6%A0%A1%E5%8D%80/buildings/nccu-seetoo-library)追溯。現行大圖以[像素對照表](display/archive-png.json)校驗；只檢查交付 WebP 時執行 `python display/verify_webp.py`（需 Pillow）。如需重做，在獨立工作目錄執行現行渲染器，再指定 `--replay-root /path/to/replay` 比對尺寸與解碼像素。生成的 PNG 僅是中間檔，不放回現行庫。
