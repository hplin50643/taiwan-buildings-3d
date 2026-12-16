# 驗證與列印限制

## 原始 STL 拓樸
直接讀取交付的二進位 STL，僅以完全相等座標焊接作記帳；不補洞、不修法線、不移除小面。
- 8646 面、4325 頂點；單一連通封閉殼，體積 52550.379 mm³。
- 零退化面、重複面、非有限數值；每邊恰兩面且方向相反，每頂點鏈為單一環；全部通過。
- 尺寸約 128.20 × 104.00 × 83.96 mm，不代表實物比例測繪。

## 全域與局部截面：未全數通過
- 0.2 mm 間距加最高點下 0.001 mm，共 420 層；輪廓均有效。
- **3 層的 0.8 mm 薄截面篩檢失敗**：83.6、83.8、83.958999 mm 的兩側高屋緣各有不耐 -0.4 mm 內縮的小截面。原浮點結果完整保留於 [qa-layers.json](qa-layers.json)，無豁免或四捨五入隱藏。
- 九處局部裁切，共 40 個檢查平面；3 個局部實體截面失敗，包括屋面裁切端與高弧緣。空白亭下裁切預期無幾何，其餘超出局部實體的空切層不當成通過厚度證據。詳見 [qa/local-features.json](qa/local-features.json)。局部裁切邊緣可產生小截面，這是篩檢限制，並未刪除警示。
- z > 3.01 mm、向下法線超過45°的面有 1486 個，總面積約 11533.98 mm²；只是表面懸垂啟發式，不是支撐生成或完整切片。
- 上揚薄屋片、曲腿、橫梁與肋條需要另行評估支撐、方向、材料與黏著。**未實際切片、列印、試裝或載重測試，不能稱免支撐、結構安全或可直接列印。**

## 格式、編輯與可重現性
- 3MF 與原 STL 三角面順序／座標完全相符，全部逐面材質有指定；lib3mf 嚴格匯入零警告，修改單一材質、存檔再開後，其他色彩／指定與幾何保留（SDK文字寫出容差 <0.0001 mm）。
- Blender 重新開啟後原網格／材質／單位與3MF一致；修改單一材質、儲存、重開驗證，不含外部貼圖或嵌入腳本。
- 五張圖均由交付網格實際渲染，CPU Cycles 固定種子，剝除PNG文字日期metadata；交付場景重開正斜視PNG位元組完全相同。
- 獨立目錄只複製生成／渲染程式，重新生成STL、3MF、mesh/palette及五視圖，對照位元組一致。Blender場景二進位不列為跨路徑位元組一致承諾，其幾何另有精確回讀。
- 原研究者完整來源及最終五視圖對照見 [qa/source-visual-review.json](qa/source-visual-review.json)；只驗證有界外觀近似，並非尺寸、材料、隱藏接頭或列印認證。

## 重跑
現行檔案校驗：執行 `sha256sum -c SHA256SUMS`。完整驗證：依 `requirements.txt` 安裝 Python 套件，另裝 Pillow 與 Blender 4.3.2，再執行 `python verify_preview_pixels.py`。
程式會在暫存區重建 STL、3MF、網格與材質清單，重繪五張 PNG 並逐位元比對原始校驗碼；再核對現行 WebP 的檔案雜湊與解碼 RGBA，重開原 Blender 場景比對原正斜視及場景報告，並執行未變更的 `verify_package.py`。PNG 只在暫存產生，不寫回工作目錄。原 PNG 可由 [固定歷史版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/c9181ed6e2637cd736d63b7c32cb5f254c6cf4a3/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E6%9D%B1%E8%8F%AF%E5%A4%A7%E5%AD%B8/%E5%A3%BD%E8%B1%90%E6%A0%A1%E5%8D%80/buildings/ndhu-zhongxing-pavilion/previews) 查閱；原始 QA 的 PNG 校驗碼沒有改寫。

需另外重跑薄截面與交換格式時，請在獨立副本執行 `qa_model.py`、`check_features.py`、`verify_exchange.py`（需 lib3mf SDK）。參數程式是編輯來源；STL 不保存語意零件。交付色彩是展示材質，未指定印表機或多料耗材。

[2026-10-21 校級交付校驗清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/224c6f9e38defe0f64e587350dc8be6afa80da4f/%E5%9C%8B%E7%AB%8B%E6%9D%B1%E8%8F%AF%E5%A4%A7%E5%AD%B8/SHA256SUMS_ZHONGXING_20261021.txt) 僅適用於該次交付的目錄，不是現行檔案清單。
