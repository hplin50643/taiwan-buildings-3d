# F3 公弢樓｜可列印外觀近似模型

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

[<img src="../../../../docs/display/table-thumbnails/73345ec1616a2a5542789166.webp" alt="正面" width="240">](display/front.webp)<br>正面

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/902209805f4ef89957714da0.webp" alt="背面" width="240">](display/rear.webp)<br>背面

</td>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/146373759c687b2db12be4d3.webp" alt="正立面" width="240">](display/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../docs/display/table-thumbnails/54ba98fa99db52a601c037cd.webp" alt="頂視" width="240">](display/top.webp)<br>頂視

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

## 現行九材質外觀


[來源界線與四視角](appearance/README.md) · [表面色 3MF](appearance/nuuf3-appearance.3mf) · [可編輯場景](appearance/scene.blend)

依官方雙照配置淡灰牆、深灰既有格柵與灰藍窗凹背；關閉入口採奶油色，原跨入口窗梃保留並同色。照片未證實 PV 頂面，屋頂維持中性，不沿歷史腳本猜測深藍電池板。入口上三階既有六個前立面用近似灰色，未延伸至踏面、側面或背面。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。


二坪山校區，官方相簿照片比對版。這是照片辨識後獨立建模的外觀小模型，並非建築測量、竣工圖或精確復原。

## 檔案

- `model.stl`：毫米單位的可列印網格，底座一體成形。
- `scene.blend`：由該 STL 匯入的預覽場景；棚架、窗格及階梯都存在於 STL，非渲染貼圖。
- `build_model.py`：幾何原始碼；`requirements.txt`：Python 套件。
- `render_preview.py`：Blender 預覽程式；`previews/front.png`、`previews/rear.png`：實際 STL 正／背面圖。
- `validate_model.py`、`validation.json`：網格檢查程式及結果。
- `evidence.json`：參考照片標題、官方來源網址與證據限制。


## 辨識特徵

四層方整長面、深豎柱與成組直向格柵、左端服務窗帶、中央突出入口及短梯、圓形刻線廣場、向前下行的寬階梯、架高太陽能棚。

## 比例與不確定處

含底座外尺寸約 150 × 106 × 76.2 mm，最長邊 150 mm。每棟各自縮放方便列印，與其他校舍並非共同縮尺。

完整後面、屋頂俯視及是否另有背側附樓未確認；側後保持簡化實牆。棚頂以平板及粗化支柱近似照片，不是結構復原。

照片被樹木或其他建築遮蔽的細部沒有足夠資訊，未以虛構設備、窗洞或新附樓補齊。基地高程、階梯級數與實際長寬高皆為近似。屋頂及側後仍需要現況補照才能提高精度。

## FDM 列印建議

- 以平底朝下；建議 0.4 mm 噴嘴、0.16–0.20 mm 層高、3 道外壁。
- 格柵單肋 0.8 mm、屋頂支柱 1.2 mm、頂板 1.2 mm；圓環刻線寬 0.8 mm。
- 門廊、屋簷及太陽能棚下方有懸空和跨距，請於切片軟體檢視支撐與橋接；建議手動支撐並檢查拆除空間。
- 不建議直接縮小，細格柵與凹刻可能消失。
- 尚未實體試印。封閉網格及單一連通檢查不代表所有列印機都可免支撐成功。

## 重建

安裝 `requirements.txt` 後執行 `python build_model.py`。檢查方式為 `python validate_model.py model.stl --longest-edge 150 --output validation.json`。Blender 4.x 執行 `blender -b -P render_preview.py` 可重建預覽與場景。

## 官方參考

- [設計學院館舍相簿](https://secretary.nuu.edu.tw/p/132-1003-1100.php?Lang=zh-tw)
- [公弢樓外觀 (4)](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_2269019_27329.jpg)
- [公弢樓外觀 (5)](https://secretary.nuu.edu.tw/var/file/3/1003/gallery/0/1100/gallery_1100_9662340_27329.jpg)

公開照片僅作研究引用，權利歸原權利人；套件不附原始照片，也不替任何來源授予授權。

現行大圖可用 [WebP 與原圖像素對照](display/archive-png.json) 校驗。在模型資料夾執行 `python display/verify_webp.py`（需 Pillow）。原四張彩色 PNG 與舊校驗表保留在[固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/a1b9e5c230381da8b9dd3701a79a67caf72a1c27/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%81%AF%E5%90%88%E5%A4%A7%E5%AD%B8/buildings/erping-f3-gongtao)，不再放在主分支。重繪請先在暫存副本建立 `appearance/previews`，再執行 `blender -b -t 4 --python-exit-code 1 -P appearance/source/render_current.py`，再以 `--replay-root /path/to/copy` 校對。
