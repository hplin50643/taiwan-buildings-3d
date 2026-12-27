# 國立中央大學人文社會科學大樓｜分構件連續補色

## 本次實讀證據

實際查看[九典聯合建築師作品頁](https://www.bioarch.com.tw/work/國立中央大學人文社會大樓/?tm=20)及完整六張圖。五張外觀照片為[投影片1-6](https://www.bioarch.com.tw/storage/2024/11/投影片1-6.jpg)、[投影片2-5](https://www.bioarch.com.tw/storage/2024/11/投影片2-5.jpg)、[投影片4-4](https://www.bioarch.com.tw/storage/2024/11/投影片4-4.jpg)、[投影片5-5](https://www.bioarch.com.tw/storage/2024/11/投影片5-5.jpg)、[投影片6-3](https://www.bioarch.com.tw/storage/2024/11/投影片6-3.jpg)。另張投影片3-5是劇場內景，不用來推導外牆。v1紀錄中第三張503的限制僅屬當時讀取，本次已成功讀取並查看。

作品頁標示2006–2011；原sources.json另列校方2012啟用記錄，里程碑不同。五張外觀照片無拍攝日期，2024/11只是檔案上傳路徑，不代表拍攝年，不宣稱2026現況或修繕後塗裝。

## 有據分區及本次119面補色

外觀照片直接支持赭黃低劇場翼、淺米灰教研／後翼院落面、粗灰高塔側殼，不能把整棟變赭黃。低翼右外牆在第二張外照可見連續赭黃；內院照進一步支持低翼院面和高翼淺米灰槽壁。

本次僅把119個原中性三角面換成既有材質，沿原面界，不增任何幾何：
- 低翼右外牆2面：近前段有照片支持，延伸至原牆完整長度屬推估。
- 低翼後回折2面：由同一閉合量體前／內／外側赭黃延續推估，不是後立面實照核對。
- 高塔另一側2面與後回折4面：延續已見粗灰殼體，維持塔前赭黃，屬同構件推估。
- 高教研翼外側2面、後外牆7面及後翼端部2面：依原完整閉合翼體延續淺米灰基礎材色，屬推估；未復原背面窗戶、條帶或精確材料邊界。
- 高翼院面原槽側壁68面及後翼院面槽側壁30面：沿既有凹槽的牆厚邊界延續淺米灰。原槽內深色背板仍是玻璃／百葉／赭黃間板的混合表觀代理，沒有把整槽塗成淺色或新增細窗。

以上外側不是裁切模型的裸剖面，而是原build_model.py中閉合完整翼體的外殼；其尺寸與窗形仍為原始簡化，補色不提升測繪精度。照片不能逐面證實所有側後材色，這是有範圍的連續性推估，不是完成全立面考證。

## 保留及限制

所有原已著色面、7種原材質的RGBA／節點Base Color／roughness原值完全不變，不新增材質。保留733頂點、1522三角面、150×146×88.8mm、transform、STL、scene.blend。原中性底座、屋頂與未辨識頂部框架、人工階梯端面、未對應的支撐／混合面等保留，不假設中性就是真實灰色。不新增窗格、百葉、磚縫、文字、招牌、植物、空調或新構件。

原高翼與塔聯集造成外凸0.5mm的朝前薄皮，沿用v1既有赭黃色域；這不是照片中精確灰框邊界，不拆新面，不新增原網格沒有分界的塔前細灰框或條材紋理。

所有顏色為未測色的攝影近似；原樓梯、平台、院深、翼長與窗口比例仍是目測研究簡化。3MF沒有AMS／耗材映射，切片器支援需另檢查。未實體試印，不保證免支撐、實體強度或建築／列印安全。

## 重建及審核

保留原scene.blend與model.stl同目錄，Blender4.3.2：

    blender -b -t 1 --python-exit-code 1 -P build_appearance.py

產生7角度900×800實網格Cycles圖，CPU、每程序1執行緒、96 samples、denoise=False，沒有字物件、stamp及PNG文字metadata。相機名稱不是地理方位。原版與新版兩組同相機對照見[比較圖](https://github.com/hplin50643/taiwan-buildings-3d/blob/a869584a4471594662703eb3fbfd2ce671f7b948/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-humanities-social-sciences/appearance-review-v2/comparison.png)，每列左為原版、右為本版，圖內無文字。

逐點／逐面／逐材質、原材料值及乾淨重建見appearance-review-v2。appearance-review是v1歷史，不代表目前材料與渲染；本版的材質證據見 appearance-review-v2 與[原發布凍結](https://github.com/hplin50643/taiwan-buildings-3d/tree/dc7e1be8309c5aeb51a6a8395e935461ecf122b1/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-humanities-social-sciences/appearance-freeze.json)。原始中性列印 QA 保留；彩色展示以[現行無失真 WebP 與像素校驗](display/render-proof.json)為準。原彩色 PNG 已由 WebP 取代，可在[固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/dc7e1be8309c5aeb51a6a8395e935461ecf122b1/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E4%B8%AD%E5%A4%AE%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/ncu-humanities-social-sciences/appearance)查閱。

來源照片、PDF和私人參考檔不隨公開包；模型渲染不是現場照片。

如需重驗彩色渲染，請使用 Python（Pillow）與 Blender 4.3.2 執行 `python verify_display.py --rebuild`。PNG 只在暫存目錄產生；不改動現行模型或校驗檔。
