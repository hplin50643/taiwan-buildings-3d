# 國立虎尾科技大學｜文理暨管理大樓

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

[<img src="../../../../../docs/display/table-thumbnails/ea4238ef099d3943f7878c33.webp" alt="前側" width="240">](previews/front.webp?raw=true)<br>前側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/a32d0b7bc2a3cff905c67cc1.webp" alt="後側" width="240">](previews/rear.webp?raw=true)<br>後側

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/42585eafb89a7ba47c3e1bd4.webp" alt="正立面" width="240">](previews/elevation.webp?raw=true)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/7efccc59e34713223c266c28.webp" alt="俯視" width="240">](previews/top.webp?raw=true)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/fb570afa15dc32e152378e60.webp" alt="斜視" width="240">](previews/left_oblique.webp?raw=true)<br>另一側斜視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

點選 WebP 縮圖可開啟同一視角的 1200 × 1200 無失真 WebP，解碼後與原 PNG 的 RGBA 像素完全相同。

[全尺寸 WebP 與像素校驗](qa/preview-webp.json) · [原始 PNG 與當時數位 QA 的固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/4d5e689127687d8dfef69a1b884295b89fab9379/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%99%8E%E5%B0%BE%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8%EF%BC%88%E7%AC%AC%E4%B8%89%E6%95%99%E5%AD%B8%E5%8D%80%EF%BC%89/buildings/nfu-cma-building)。原圖記錄留作歷史證據；現行校驗已移轉至無失真 WebP。

[第三教學區](../../README.md) · [學校模型](../../../README.md) · [全部模型](../../../../../README.md)

**完整相連主要外觀近似模型**；校本部（第三教學區，文化路64號）。不是第一教學區校門、經國體育館入口段，亦不是鄰近人文科學大樓。

## 範圍與版本

依2007公開都市設計審議平立剖及建築師六張完成實拍交叉製作。作者頁載2010完成；實拍原始拍攝年月未知，不能以2018上傳路徑當拍攝年，**不宣稱2026現況、竣工測繪或實測尺寸**。設計900公分柱距與各層高程用作名目比例（1設計公尺對2.7展示毫米），未見細部依設計圖簡化。

包含北側3層低翼、南側9層高翼及其錯位關係、低翼圓形報告廳、露出的B1採光中庭和外側採光井、1–3F不同位置連橋與院內階梯、低翼3F露臺、南翼不對稱逐層退臺、半戶外樓梯、屋突服務區、主院曲面膜與塔頂小膜。屋突不是完整第10層；圓廳屋頂是戶外平台，不加玻璃圓頂。中庭、橋下、退臺與樓梯槽是幾何負空間，不以黑面冒充開口。

排除鄰棟、球場、全校道路樹木及地形、封閉地下室內部、室內隔間與家具。底座與外地坪是展示支撐，不是測繪整地。

## 檔案

- `scene.blend`：可編輯三角網格、分面材料、毫米場景及五視角用相機；不是僅供觀看的圖片。
- `model.3mf`：相同實際三角形與8種不透明基礎材料，可改色；須以支援3MF材料的軟體讀取。
- `model.stl`：同形狀單網格，STL本身不儲存色彩或透明度。
- `previews/`：front、rear、elevation、top、left_oblique，皆從實際交付mesh渲染，不是實景照片或概念圖。
- `build_model.py`、`render_model.py`、`rebuild.py`：可重建幾何／材質／五圖。其餘驗證腳本與`qa/`記錄實際檢查。

## 精度／列印

外殼、橋梯、退臺與膜範圍以圖實互證；窗細格、百葉數、磚紋、扶手、膜曲率／縫／連接、機電門窗不是逐件竣工測繪。PDF平面轉世界座標已反射單一水平軸，前後手性以正／背立面與實拍互核。主膜兩長邊錯位約半跨，名目外表高程18.9–22.6設計公尺，曲率和節點屬近似；5F/8F雙高露臺保留空洞並設外緣中間框樑。背面上端兩片白盲板及另一角通高玻璃帶有保留。照片可見材料優先：暖米色翼身、灰圓廳、銀灰金屬、暗玻璃、乳白膜。深色玻璃採不透明微型代理；封閉室內實體化。欄杆與膜為列印加厚，不是結構分析。

**未做實體列印。** 橋、膜、凹口上樑、挑出平台須規劃支撐；水密、切片和交換格式通過不等於免支撐或保證任一機器能成功列印。局部薄件與膜法向厚度的實際數值、檢查範圍見QA，不以全局切片掩蓋局部薄處。

## 重建

建模 Python 需 numpy、scipy、trimesh、manifold3d、shapely、rtree；模型交換驗證另需 lib3mf。原生渲染使用 Blender 4.3.2，精確重現 WebP 使用 Pillow 13.0.0 / libwebp 1.6.0。
```sh
python verify_package.py
python rebuild.py --output /new/empty/output --blender blender
blender -b -t 4 --python-exit-code 19 --python verify_render.py
```
`rebuild.py` 在獨立暫存渲染，核對四個核心檔案與五張原 PNG 的封存雜湊，檢查 RGBA 像素並輸出已校驗的全尺寸 WebP。保留原生渲染腳本和歷史 QA；需要全套模型檢查時，請將模型資料夾複製到獨立目錄後執行 `python run_all_checks.py --lib3mf-python /path/to/python-with-lib3mf`。原始照片／PDF未打包，也不參與重建。

精確套件版本見`qa/toolchain.json`。`render_detail.py`另從交付Blend內部相機渲染中庭QA圖；只增兩盞檢查用燈，未切割、隱藏或增加mesh，亦不改寫交付Blend。

依賴／Blender／作業環境不同時，不保證渲染byte一致；隨包QA記錄本次乾淨重建及存讀驗證。

