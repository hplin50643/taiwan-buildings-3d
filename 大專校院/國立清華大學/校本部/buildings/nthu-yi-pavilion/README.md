# 國立清華大學｜奕亭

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

[<img src="../../../../../docs/display/table-thumbnails/6362d8392acea36047445a59.webp" alt="奕亭完整簡化外觀" width="240">](display/full/front.webp)<br>奕亭完整簡化外觀

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/1801181427e2cb04210372fe.webp" alt="背側推定面" width="240">](display/full/rear.webp)<br>背側推定面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/15e6429ad5d93a5a616e9562.webp" alt="正立面" width="240">](display/full/elevation.webp)<br>正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/4df0513d6a19b41f43bcf141.webp" alt="俯視" width="240">](display/full/top.webp)<br>俯視

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/ec575c71e975390d7db94388.webp" alt="左斜視" width="240">](display/full/left_oblique.webp)<br>左斜視

</td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

依2010、2012、2013、2018歷史照片重建的完整簡化木亭；位於校本部南側奕園。不是整座奕園、不是南大校區，也不是2026現況測繪。

- [彩色可編輯 Blender](scene.blend)、[彩色3MF](model.3mf)、[單色STL](model.stl)
- [正面斜視](display/full/front.webp) · [背側推定面](display/full/rear.webp) · [正立面](display/full/elevation.webp) · [俯視](display/full/top.webp) · [左斜視](display/full/left_oblique.webp)
- [來源與推定界線](SOURCES.md) · [檢測與列印限制](QA.md)


低四坡方屋頂、四角木柱、柱旁梯格、屋下屋架及側後長凳低欄。前方中央通道保持開放。後側欄格規律化為推定，沒有獨立後側全貌照片；不是修復級或全向實測複製品。

模型138×138×98 mm，屋頂126 mm、主柱外跨102 mm；只是比例化模型毫米，不對應已知實尺寸。灰色底板為人工連接展示底，不是測量鋪面。屋頂中央名義約3.2 mm垂直厚度（斜面與簷口不同）、低欄竿名義1.7 mm；不等於任何位置最小法向壁厚。

3MF/Blend各面配置五色展示材質；沒有宣稱多色擠出機映射。STL沒有顏色。Blend保留實際三角網格、可個別編輯材質，不附原始照片、文字腳本或外部貼圖。

## 重建
- [SHA-256 校驗清單](SHA256SUMS) · [WebP 驗證程式](verify_full_webp.py)。
點選各縮圖可開啟原尺寸無損 WebP。[原始 PNG 歷史存檔](https://github.com/hplin50643/taiwan-buildings-3d/tree/4e98a277c4fd3ec0794575ad445e8ed75fc1b18f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-yi-pavilion/previews)保留原始位元組校驗；網站與現行套件使用 WebP。所有預覽均來自同一交付網格，不是 AI 想像圖。

Python 重建依賴見 [requirements-rebuild.txt](requirements-rebuild.txt)，Blender 4.3.2。原生重建會在指定的新目錄生成暫存 PNG，不會覆寫交付檔。拓樸、特徵與場景檢查分別見 [qa_model.py](qa_model.py)、[check_features.py](check_features.py)、[verify_scene.py](verify_scene.py)；[交換驗證](verify_exchange.py) 仍使用 lib3mf，BUILD_PYTHON 可指定建模環境。
```sh
python verify_package.py
python verify_full_webp.py --strict-retired
python rebuild.py --output ../independent-rebuild-new --blender blender
blender -b -t 2 --python-exit-code 19 -P verify_render.py
```

**沒有實際試印。** 屋簷、屋下斜撐、橫格、長凳都有懸空/橋接；請先用切片器選擇方向與支撐並檢查薄處，不能稱免支撐可印。歷史照片明暗差異與風化使材色只屬近似。
