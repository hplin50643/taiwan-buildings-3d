# 數位檢查

QA.json記錄14項幾何/交換格式；REBUILD-QA.json比對獨立新目錄重建頂點、面、材質和STL雜湊；BLEND-QA.json比對可見網格；FRAMING-QA.json檢查5總覽至少1%留白，局部允許裁切。

PASS只涵蓋上述檢查，不等於全棟測繪、全面厚度/列印驗證。未正式切片、未實體試印。初次生成有20個風扇圓片與外機之間小間隙，已修至實際相交，修正後保持所有20個特徵並通過單連通檢查。

歷史 RENDER-BINDING-QA.json 記錄遷移前每張 PNG 的 SHA-256、尺寸與該次渲染記錄的相機位置/目標/縮放，同時綁定網格與渲染程式雜湊。六張圖均於同一最終程式版本重新渲染。正立面模型頂界約第194像素（900像素高度），並未貼邊。

目前六張全尺寸 WebP 已和重新渲染逐 RGBA 像素核對；現行雜湊見 [PREVIEW-PIXELS.json](PREVIEW-PIXELS.json)，舊 PNG 與歷史校驗見[遷移前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/57ee3bd5fae6394c97ee6800a87e0d95d71dcf3c/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-li-dorm-front-facade-segment)。
