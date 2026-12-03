# 成大建築科技大樓 A005｜側背材料延續補色

## 棟別與原檔界線

只做國立成功大學光復校區GIS A005建築科技大樓、原sources.json記錄財產碼R1A-37-0；不是南側歷史建築系館、C-Hub、耐震擴建館或學生活動中心。原1718頂點、3432三角面、transform及150×145×132mm尺寸完全不變，沒有切割、增加或重排網格。原BLEND網格物件誤名Printable_NCKU_student-activity-center，依要求保留，不把此名當身分證據。原A005 build/source與實照的高層紅磚體、加高中央、突出灰石弧廊相符。

只修改appearance系列、兩份中文README、此說明、模型checksum及本次補色QA；原scene.blend、model.stl、build_model.py、三張previews與歷史審核檔不變，不增列原不存在的OBJ。

## 本輪實讀來源與限制

本輪重新下載並親看[校方素材網3402照片](https://material.ncku.edu.tw/picture.php?/3402)，[原照片網址](https://material.ncku.edu.tw/_data/i/upload/2025/02/05/20250205124927-ec504f9e-me.jpg)。可見紅磚主牆、窗凹口、灰石外凸弧廊及較淺底面，確認原材料族與構件關係。

[3404照片](https://material.ncku.edu.tw/picture.php?/3404)本輪下載回HTTP503，未重試或改途徑，沒有宣稱親看。舊appearance-review與原README的兩張／十張照片研究是歷史來源記錄，不能當本輪重讀；本輪也未重讀GIS、財產PDF、3406或其他照片。紀錄見[來源實讀檢查](appearance-review-v2/source-read-records.json)。照片網址2025/02/05是上傳路徑，不是拍攝日；拍攝時間未知，不稱2026全棟現況查證。來源照片只作私人研究，不放公開模型、渲染或貼圖。

## 737面補色與推估

原build_model.py明示完整紅磚主體及相反長側窗凹；背牆是未建窗的素面近似，不是人工建築剖切面。因此沿同棟同構件外牆材料合理延伸，而不是只因舊版「未知」保留整面灰牆：

- 256面：+X相反長側完整主牆沿用紅磚材料1（#A85E49）。
- 6面：+Y主體及中央加高段背牆，同紅磚材料1。
- 4面：中央加高段左右牆，同紅磚材料1。
- 336面：相反側42個既有窗凹完整上下左右回折，同紅磚材料1，延續既有前窗回折近似。不新畫細金屬框。
- 84面：42個原真窗背各兩面，沿用材料3（#46524F）不透明玻璃／反射／室內／陰影綜合代理，不是整棟新增玻璃。
- 6面：前灰石門廊的相反端面與外露背回折，沿用灰石材料2（#A6A69D）。
- 8面：灰石弧廊兩端既有連接端面與原64分段曲面尖端，材料2。
- 37面：弧廊底面材料2，照片可見淺底面但無校準色票，統一原灰石材料族是簡化推估。

上述是原材料家族的合理延續，不代表每個側背三角都有同角度照片佐證。分類逐一檢查三角的全部頂點、原盒形構件邊界、真窗背平面和原64分段橢圓支撐平面，不採中心點染色、不任意高度截色、不產生斜向三角色塊。所有原彩面及全部五種原材料RGBA、BSDF Base Color、roughness完全保留，原門廊深凹背仍是磚／窗／陰影混合代理，不當玻璃。

## 保留的中性面與模型近似

剩75個中性面逐面記錄：22面為人工展示底座，53面為主體／加高段、前門廊及弧廊的水平屋面。屋面可能有防水、鋪裝、植物等不同材料，不以外牆材質覆蓋；弧廊照片上方有植栽，原模型未建，不捏造。中性表示本次不細判材料，不等於實物必為灰色。

不增加背窗、磚縫、淡色細帶、窗框根數、冷氣、設備、植物、文字、藝術品、周邊館舍或室內。原較厚凹槽／拱廊、構件比例與深度皆為迷你模型近似，不是測繪、BIM或修繕色票。

## 重建、格式與渲染檢查

使用原scene.blend與本版build_appearance.py，在Blender4.3.2執行：

    MALLOC_ARENA_MAX=2 LP_NUM_THREADS=1 OMP_NUM_THREADS=1 blender -b -t 1 --python-exit-code 1 -P build_appearance.py

可加 `-- --skip-render` 只重建外觀模型。原scene只讀不覆寫。七張900×800實際網格渲染：正斜、背向、正立面、來源近似角度、左、右、上；相機名稱不等於地理方位。Cycles CPU，96samples，seed0，單執行緒，denoise=False；無文字物件、stamp或PNG文字metadata。兩張原版對照使用相同幾何、相機、燈光與材料，僅還原全部原面材料指標。

本輪原新BLEND逐頂點、逐面連接與順序、transform、尺寸、原彩面與材料值核對；3MF逐點坐標、每面連接、p1/p2/p3、單位、build及palette核對BLEND與原件。乾淨目錄重建3MF與materials JSON逐byte一致，BLEND語義一致。檢查見[appearance-review-v2](appearance-review-v2/)與[原始封存清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/4c31fbf058c6820dec3390fd4cf019ebada96183/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%88%90%E5%8A%9F%E5%A4%A7%E5%AD%B8/%E5%85%89%E5%BE%A9%E6%A0%A1%E5%8D%80/buildings/architecture-technology-building/appearance-freeze.json)；原appearance-review維持歷史，不作新版素材綁定。

原0.01089% opening loss、132薄篩層與660截面是歷史數位QA，本輪未重跑列印檢查、切片路徑或實體試印。深拱口、高廊上緣、側凸廊底及窗凹仍需支撐與拆除評估，不保證全域最小壁厚、免支撐、任意縮放或多色機器耗材映射。

[現行 WebP 展示圖與校驗](display/README.md)。
