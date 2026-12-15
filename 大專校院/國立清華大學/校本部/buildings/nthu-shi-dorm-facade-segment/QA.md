# QA 結果

- 14項幾何/格式檢查PASS：finite、正面積、watertight、winding、正體積、單連通、每edge兩面、STL三角一致、3MF頂點/面/材質/毫米、重載STL封閉與正面積。
- 新暫存資料夾精確重建：頂點、面、材質及STL SHA256一致。
- Blender保存的網格/材質一致、沒有圖片紋理嵌入。
- 六張現行無失真 WebP 與重新渲染的完整 RGBA 像素相同。原本 PNG／網格／渲染器雜湊及相機證據保留在[遷移前固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/ab13565e9300682554bde80cb7a08bfeefbf437f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%B8%85%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nthu-shi-dorm-facade-segment)；現行像素雜湊見 [PREVIEW-PIXELS.json](PREVIEW-PIXELS.json)。
- 五個全景視角均保留至少1%邊界；entry_detail為有意裁切的窗跨細節，不代表入口。
- 官方兩張完整照片與六張預覽人工比對：可見形態支持此有限截段。未驗證整棟、測量精度、現況時間或試印。

細項見各JSON。單連通與封閉不代表實際建築資訊完整。
