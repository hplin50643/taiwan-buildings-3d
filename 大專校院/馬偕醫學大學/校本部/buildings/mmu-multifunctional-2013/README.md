# 馬偕醫學大學｜多功能教學活動中心（K棟）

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

[<img src="../../../../../docs/display/table-thumbnails/b3c43ca14b553450e70da8b2.webp" alt="坡下長玻璃面" width="240">](appearance/previews/front.webp)<br>坡下長玻璃面

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/9c74de72a671c4d581fc64f5.webp" alt="坡上入口與教室翼：未確認面中性" width="240">](appearance/previews/rear.webp)<br>坡上入口與教室翼：未確認面中性

</td>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/03c44795d966330e0bfd4b61.webp" alt="坡下正立面" width="240">](appearance/previews/elevation.webp)<br>坡下正立面

</td>
</tr>
<tr>
<td width="33.33%" align="center">

[<img src="../../../../../docs/display/table-thumbnails/0666969b79910ba99964e205.webp" alt="屋頂：未確認中性" width="240">](appearance/previews/top.webp)<br>屋頂：未確認中性

</td>
<td width="33.33%" align="center"></td>
<td width="33.33%" align="center"></td>
</tr>
</tbody>
</table>

可點縮圖開啟無失真大圖。[現行渲染與像素校驗](appearance/display/preview-proof.json)。

2013落成版本的來源限定外觀近似模型。現校名為馬偕醫學大學，2025年8月1日前為馬偕醫學院，兩者為同一學校；不是馬偕醫護管理專科學校。本件只含活動中心，未含相鄰教研樓、宿舍或整個校園。

[原STL](model.stl) · [可編輯Blender網格](scene.blend) · [參數源碼](build_model.py) · [來源](sources.json) · [完整QA](qa-summary.json) · [原面ray](architectural-ray-check.json) · [逐構件loss](feature-loss-locations.json)

## 最新可見外觀配色

[六材質通用 3MF](appearance/mmu-appearance.3mf) · [彩色 Blender scene](appearance/scene.blend) · [四圖、來源與色界限制](appearance/README.md)。依既有坡下實照補低層／右端紅磚、白框、深玻璃與細窗格，未確認屋後中性。原 STL 位元保留；僅交換網格為右端主要磚白色界作共面細分，2,881 頂點／5,778 面，並非原面序不變。原兩柱 78 筆角損樣本與歷史 QA 仍適用，未作新 FFF／試印。

## 建模依據與範圍

- 建築師2000px三樓平面，0–6m尺約133px，描出矩形場館、側設備帶、五邊形白禮堂、入口外伸教室翼。採每來源像素0.078毫米，約1:578；圖北箭頭向模型+X，模型+Y為坡下玻璃面，未把紙張上方誤當北。
- 校方1–4F用途圖確認側房、教室與禮堂的層次；場館挑空不做四個等高外觀樓層。室內填實為外觀列印模型，並非可拆樓層或室內模型。
- 建築師／承包商實照與空拍支持大跨近平屋頂、兩側開放設備槽、五角折面白禮堂、坡下長玻璃與坡上五大跨兩排窗。坡地以入口高平台及階梯近似，非地形測繪。
- 白禮堂端部真凹口、後接玻璃分格及下小窗帶；入口翼外廊有真通空，沒有用黑色面假造通廊。細窗框融合背牆；玻璃不通穿整座建物。
- 2011–2012施工與2013作品年依來源分別記錄。2024校方頁面及NLSC2024標示用於後期對照，航照標示年不宣稱精確攝影日。照片與平面不保證同年測繪。

## 有界尺度與簡化

含底座150 × 108 × 約38.4毫米，底厚3毫米。模型主館離底座頂約35.4毫米，對應約20.47公尺；18–22公尺僅照片配景界限，沒有取得官方分棟高度或標高剖面。平面最大包絡約80 × 54公尺，屋面航照有視差，不當成牆基測量。

保留屋頂折面及高低差，主屋面不增造尖脊。禮堂原始影像配景尖端39毫米只局部截至38.2毫米，削0.8毫米，並非整個禮堂降低：實際平面38.3906平方毫米，最小旋轉外接框寬5.40913毫米，原STL向下實體根已核。這是列印幾何簡化，不是真實建築的平頂尺寸。極細欄杆、百葉葉片、設備管線與室內隔間省略；照片遮蔽處小窗不宣稱逐扇精確。來源原圖/PDF不重新散布。

以下均為最終模型毫米，不是來源像素或公尺：
- 大窗細分格寬0.6、凸出玻璃背面約0.325，融合厚背牆；選點原面法向連續實體62.85毫米以上。這些分格不是0.6毫米獨立細柱。
- 白禮堂高玻璃凹深5.1、小窗凹深3.5；分格面深4.625。原面法向剩餘連續實體最小34.228毫米（所列四探點），沒有封閉薄前皮。
- 入口平台頂13.4、外廊簷底21.2，淨高7.8；入口翼外廊通至教室背牆，長向通至門廳。階梯與平台連接、門廳凹口、設備槽開天皆有原STL ray證據。

## 數位QA與明示角損例外

[驗證報告](validation.json)、[0.2毫米逐層](layer-opening-check.json)、[每個原Polygon](layer-component-check.json)、[逐構件定位](feature-loss-locations.json)、[原面與根接ray](architectural-ray-check.json)。原始STL只合併完全相同座標作拓撲檢查，不repair、不重算法向吞錯。

原始網格單殼、水密、每邊兩面、vertex-link單環；無分離封閉內腔殼。每個原Polygon在0.4毫米erosion及opening後均未消失或分裂。獨立源碼重建STL SHA一致，保存Blend實際幾何一致，7張actual-STL PNG逐位元重現。逐構件高loss不可用整層平均代替。

**特定例外：入口翼兩根2.4毫米方柱，在78個跨層樣本中有純角損。78是樣本數，不是柱數。** 最大opening損失2.3984824%，保留97.6015176%；全部落在原方形四角0.41毫米鄰域內。原STL X/Y法向均至少2.39999毫米，向下接平台／底座、向上接22.6毫米簷頂，無分裂／消失。此具體例外經外觀主審原則接受，已由獨立原STL幾何審核重現；不是放寬其他薄皮或全域壁厚標準。

底座朝下，入口外廊、白禮堂局部懸挑與簷口可能需要支撐。數位篩檢不是Cura/Prusa工具路徑、全域最小壁厚證明或實體試印，不保證免支撐或任意尺寸縮小可印。

## 重建

安裝 [requirements.txt](requirements.txt) 所列套件，並使用 Blender 4.3.2。歷史檢查會重新渲染並讀取原始 PNG 位元組。從儲存庫根目錄依[歷史 QA 操作方式](../../../../../tools/README.md#歷史-qa)，在固定版本的暫存副本依序執行。

```sh
python tools/run_historical_qa.py \
  "大專校院/馬偕醫學大學/校本部/buildings/mmu-multifunctional-2013" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 \
  -- sh -ec '
    python build_model.py
    blender -b -t 4 -P render_preview.py
    python run_all_checks.py
'
```

以上各項檢查須以 0 結束且 `checks` 全為真。Python 原始碼提供參數，交付的 `scene.blend` 是由 STL 匯入的可編修單網格。

現行圖像可依[WebP 發布與校驗](../../../../../tools/README.md#webp-預覽發布與校驗)核對。以下以正面為例，將暫存重繪轉為全尺寸無失真 WebP，並依發布清單核對像素。

```sh
python tools/rebuild_webp_previews.py \
  "大專校院/馬偕醫學大學/校本部/buildings/mmu-multifunctional-2013" \
  --publication-manifest tools/webp-publication.json \
  --preview previews/front.png --output-dir mmu-front-webp \
  -- blender -b -t 4 -P render_preview.py
```

 
歷史坡下正視（歷史檔案留存，不作本頁預覽） · 歷史側視一（歷史檔案留存，不作本頁預覽） · 歷史側視二（歷史檔案留存，不作本頁預覽）

獨立補充：192層482原Polygon零侵蝕／opening分裂或消失；兩方柱78個跨層樣本最大損失2.39848241135%、保留97.6015175886%，原四角0.41mm鄰域外損失為0。指定原三角面法線最小量得2.3999977mm，上下根實連重現。整層最大損失0.12703223848%不能取代此構件警告。禮堂局部平頂實際面積38.39061226mm²、旋轉外接框最窄5.40912916mm；指定點從z38.199向下連續28.199mm才出實體，這只證明該點根接，不能當全域壁厚。外廊、入口與折面禮堂仍須評估支撐及拆除，不得任意縮小，尚未實際試印。

## 保留的歷史展示

原 scene.blend 與七張舊圖完整保留：坡下（歷史檔案留存，不作本頁預覽）、坡上（歷史檔案留存，不作本頁預覽）、坡下正視（歷史檔案留存，不作本頁預覽）、西側（歷史檔案留存，不作本頁預覽）、東側（歷史檔案留存，不作本頁預覽）、坡上低角（歷史檔案留存，不作本頁預覽）、頂視（歷史檔案留存，不作本頁預覽）。歷史 QA 仍指原 STL／scene／舊圖；本次新圖與表面細分交換網格另行驗證，沒有改寫舊製造紀錄。

