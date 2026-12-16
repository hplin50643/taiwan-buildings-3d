# QA｜NUK Humanities C

## 已實際完成

- 官方來源 DWG SHA256 與現有來源紀錄相同；親看 C 四立面、1F、RF、兩剖面及 C 明標照片。獨立視讀發現四個通風帽寬度錯讀，已改為狹長1m名目寬。
- 最終單一 union 網格：3,464點、7,388三角面；有限座標、正面積、每條邊剛好兩面、繞向一致、正體積、單連通；重新送入 Manifold 顯示 NoError。
- 初版欄杆／立柱共平面交界造成零面積三角形，原始面檢查有抓到；改為立柱略寬於橫桿，再生成及全面重驗通過。沒有在驗證階段用補洞或容差焊接掩蓋。
- STL原始 binary triangles逐一與交付網格 float32座標完全一致；只做精確相同座標重新索引後亦封閉、繞向一致，無 epsilon 焊接。
- 3MF：一個網格、毫米單位、全部三角索引／7色逐面材質一致；頂點文字格式往返最大誤差 <0.000001mm。是完整 core XML/幾何比對，**沒有冒稱 lib3mf 嚴格讀取器檢查**。
- 在另一全新輸出目錄重跑 `build_model.py`，頂點／面／材質陣列逐項完全相同。
- `scene.blend` 可見主網格與同一交付陣列核對；377個可編輯來源構件另外隱藏，不能誤作列印拆件。7材質；無外部照片或嵌入腳本。
- 預覽由最終交付網格直接渲染；代表角度 yaw36.87°／俯視角23.43°；教室側另採低視角以免屋簷遮住窗門。

## 未做／限制

沒有實體試印、沒有全域最薄壁保證、沒有無支撐保證；中央長雨棚／出簷／細欄杆需切片器檢查。Boolean與邊拓撲檢查不等於實際列印成功或所有製程的自交認證。沒有現場測量、沒有2026四向照片完整覆核。尺寸來自正式設計圖，不承諾每一細節已施工。

證據見 `qa/mesh-exchange-validation.json`、`qa/scene-validation.json`、`qa/reproducibility.json`、`qa/visual-review.json`、`build-summary.json` 和 `render-manifest.json`。第三方來源圖面不在本包。

## 現行預覽與校驗

- 8 張全解析度預覽為 1600 × 650 無失真 WebP。與原 PNG 及獨立 Blender 4.3.2 重繪的解碼 RGBA 完全一致；既有縮圖、模型、材質與輸出角度不變。
- `SHA256SUMS` 是現行交付檔案的 SHA-256 清單。`qa/webp-preview-proof.json` 紀錄尺寸、原 PNG／現行 WebP 編碼 SHA-256 和共用的 RGBA SHA-256；`verify_webp_previews.py --rebuild` 在暫存重繪並做像素核對。
- 原有 `manifest.json`、`qa/render-files.json`、`qa/visual-review.json` 和 `qa/reproducibility.json` 保留歷史檔案與當時測試證據，並非現在的檔案清單。可在[遷移前的交付清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/0ea86ca2f3a9a99e315d01be5f0a8a6a11730c88/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-humanities-c/manifest.json)和[較早的發布清單與編碼校驗](https://github.com/hplin50643/taiwan-buildings-3d/blob/273a592b9c36d76f4ce7568c61756d441af6ef67/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E9%AB%98%E9%9B%84%E5%A4%A7%E5%AD%B8/%E6%A5%A0%E6%A2%93%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/nuk-humanities-c/manifest.json)追溯；原 PNG 仍可從該固定版本讀取。重繪的 PNG 編碼可能不同，不冒稱逐位元組重現。
