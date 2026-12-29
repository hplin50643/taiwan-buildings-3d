# 僑光科技大學圖資大樓

## 模型預覽


<table width="100%">
<thead>
<tr>
<th width="33.33%"></th>
<th width="33.33%"></th>
<th width="33.33%"></th>
</tr>
</thead>
<tbody>
<tr>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/fa4c85b400812723d9fe4c3e.webp" alt="正面與來源支持區域" width="240">](appearance/display/full/front.webp?raw=true)<br>**正面與來源支持區域**

</td>
<td width="33.33%">

[<img src="../../../../../docs/display/table-thumbnails/831b64955c9aacc82fba1a6f.webp" alt="背面與未註冊中性牆面" width="240">](appearance/display/full/rear.webp?raw=true)<br>**背面與未註冊中性牆面**

</td>
<td width="33.33%"></td>
</tr>
</tbody>
</table>

## 現行外觀版（2026-11-13 局部補色）


[來源界線與四視角](appearance/README.md) · [現行 SHA-256](PUBLIC-MODEL-SHA256SUMS) · [表面色 3MF](appearance/oculib-appearance.3mf) · [可編輯場景](appearance/scene.blend)

依官方歷史日照，僅原獨立黃色遮陽、圓筒玻璃凹背及精確銀灰框環；2026-11-13 另只為前側指定 214 面補近似深灰；其餘大牆、未註冊面與冠部打印補強中性，不宣稱完整立面或現況復原。 原 STL 與歷史 QA 不變；這是外觀改善，不是新增幾何。原單色正面（歷史檔案留存，不作本頁預覽）／原單色背面（歷史檔案留存，不作本頁預覽）


2007 年完工主體的公開影像比例近似模型，包括西圓筒冠環、後長高翼、東突出高翼與屋突、南低館退台及北低附體。這是單棟階段成果，不代表全校完成，也不是測繪、結構或施工模型。


北上頂圖（歷史檔案留存，不作本頁預覽） · 實際網格可見邊頂圖（歷史檔案留存，不作本頁預覽） · 冠局部（歷史檔案留存，不作本頁預覽）


## 比例與不確定性
- 全件含底最長 **150 mm**，單位毫米；長寬高及 SHA 以 validation.json 為準。腳本原型 1 m 對應 1.6552519477888414 mm。底座朝下。
- 主翼西頂 50 m、東頂 55 m、東核心 57 m、圓筒帽 55.8 m、冠頂 60.35 m、南退台 23 m，都是照片配景的名義參數，沒有官方測高。起始 50–70 m 僅試配範圍，不是測量誤差界。
- 地景厚高 1.3 m 為示意；未自動外露兩層地下室。官方 B2 至 12F 與用途證據不等於等距樓板，立面依各面可見窗組建立。
- 2024 與圖內標年 2016 的完整屋頂核冠環及各翼，後者服務名 PHOTO2018 不等於拍攝年。長頂約 68–72 m、冠外徑約 26–27 m 為投影量級；高屋頂視差不能當地面牆基或懸挑尺寸。
- 官方南面、北西背面、冠近景與入口實景互核；官方照片未標攝影年份，因此不是同年精確復原。東短端未知細窗保守省略，未推造全棟精確窗數。
- XR 1–3F 為左截館內配置、無尺寸與北箭頭，未當完整足跡。5F 露台用途證據沒有提供露台尺寸。冠下低館保留實體連接，只作有源局部入口凹廊，不挖穿成空院。

## 列印化與限制
- 冠環、16 放射梁、圓筒豎框、窗簷與白框已加厚；冠內裙為連續近似板，原分片細縫省略。局部梁下根接板與雙環間短接條是列印補強，不是真實構件測量。
- 白框柱保持連續根接，窗槽不橫切柱；玻璃以背靠淺凹與粗化細框表意，窗簷向背牆延伸。不可把抽象窗格當精確立面。
- 冠斜梁、環、入口棚與挑窗簷需要切片支撐檢查，拆支撐時保護細件。不要任意縮小。尚未實體試印，沒有保證免支撐或所有印表機可印。
- 原面首實體弦後有空氣的短弦保留在嚴格報告中；鄰面連根證據另列，不能把遠處背牆當壁厚。數位採樣與 0.8 mm opening 都不是全方位最小壁厚保證。

六個原 flags 經獨立高精度核查全部具有正長度外表面沿面區間；原「4 parity誤報／2延長材料」解釋已撤回，不能把沿面延長當厚度。原 JSON／flags／false／exit1 保留。詳見 [獨立限定例外及更正](independent-review.md)。

## 檔案與重現
- build_model.py：原創參數源；model.stl：實際交付網格；scene.blend：由該 STL 匯入的可編修網格。
- requirements.txt 與驗證腳本可在模型目錄重跑。Blender 4.3.2 為預覽重現基準。詳見 [QA](QA.md)、[來源](sources.md) 及 sources.json。
- 公開包只含原創模型與實際 STL 圖，不附第三方來源照片、整篇 PDF、私人對照或未准舊候選。

原單色可見邊頂圖可在暫存副本先渲染，再用剛產生的頂圖繪製可見邊。從儲存庫根目錄執行，輸出為核對過像素的 WebP 與校驗紀錄。

```sh
pkg='大專校院/僑光科技大學/校本部/buildings/ocu-library-information'
python3 tools/rebuild_webp_previews.py "$pkg" --preview previews/top-lines.png \
  --publication-manifest tools/webp-publication.json --output-dir ocu-top-lines-webp \
  -- sh -c 'blender -b -t 4 -P render_preview.py && python3 render_top_edges.py'
```

要重跑原單色 PNG 的檔案位元組校驗，請使用 [歷史 QA](../../../../../tools/README.md#歷史-qa)。

```sh
python3 tools/run_historical_qa.py "$pkg" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 --scratch-parent /tmp \
  -- python3 check_render_rebuild.py
```

## 獨立審核完成

本次限定例外已核可，原 strict false／exit1 如實保留。完整數字、根接範圍及六旗標更正見 [獨立補充](independent-review.md)。[輔助配景局部圖](previews/frontfit.webp)供對照，主要正背圖完整含底。
