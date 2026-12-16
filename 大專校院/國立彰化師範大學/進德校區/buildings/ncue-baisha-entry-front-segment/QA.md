# 幾何與交換檔驗證

- STL：4,112 三角面、1,974 精確焊接頂點；單一連通封閉殼、正體積。直接讀取原始二進位 STL，僅完全相同坐標焊接，不修補、不補洞、不刪薄片。
- 邊入射均為 2 且方向相反；每個頂點連結是一個簡單閉環；無退化面、重複面、非有限值或反向儲存法線。詳 `qa-topology.json`。
- 590 個截面：每 0.2 mm 加最高點下 0.001 mm，所有輪廓有效；每個正實體連通區經向內 0.4 mm 侵蝕仍存活。無忽略薄片規則。這項判準**不能證明每個局部細節都有 0.8 mm 厚度**，詳 `qa-layers.json`。
- 局部窗框寬 0.9–1.0 mm，有牆面背板；格梁寬 1.4 mm、底座厚 3 mm、階高 0.75 mm。設計尺寸與門洞多高度通透檢查見 `qa/feature-validation.json`。不把階高當壁厚。
- 3MF：lib3mf 嚴格讀取零警告；單一有效定向流形，坐標與 STL 精確相同；7 種材質全有面。實際修改一色、寫檔並回讀，其他色與分配保留，坐標差 < 0.0001 mm。另重跑生成確認決定性檔案雜湊。
- Blender：讀回交付 .blend，逐面／逐頂點與 3MF 對照，實際改材質存檔再開，確認其餘材質及幾何不變；無嵌入腳本、照片或外部資產。
- 預覽直接渲染交付三角網格，沒有修圖代替幾何。前、後、正面、頂面、低視角入口共 5 張。後視圖是模型裁切面，不是現場後立面。

## 未驗證項目
沒有機器切片、耗材／擠出機指派或實體試印。門洞約 43 mm 跨距與梁格、斜角肩部須在切片器規劃支撐，或另作拆件；不宣稱免支撐。縮小模型會縮小 0.9 mm 窗框，請重新檢查。影像只有相對比例，不能把模型 mm 轉成實際建築尺寸。

## 現行放大圖與校驗

5 張 1200 × 1200 無失真 WebP 與原始 PNG 的解碼 RGBA 相同。獨立用 Blender 4.3.2 重繪，也可逐位元組重現原 PNG。模型及既有縮圖不變；重繪只在暫存保留 PNG。

[現行檔案清單](SHA256SUMS) 與 [WebP 檔案及像素校驗](webp-preview-proof.json) 用於現行交付。`qa/render-manifest.json` 是原始 PNG 編碼的歷史證據，不當成現行路徑清單；見 [原發布版 SHA-256 清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/66522a1ee9b3818e5da02262f9508cba92c6620e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%BD%B0%E5%8C%96%E5%B8%AB%E7%AF%84%E5%A4%A7%E5%AD%B8/%E9%80%B2%E5%BE%B7%E6%A0%A1%E5%8D%80/buildings/ncue-baisha-entry-front-segment/SHA256SUMS) 與 [原始渲染檔清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/66522a1ee9b3818e5da02262f9508cba92c6620e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E5%BD%B0%E5%8C%96%E5%B8%AB%E7%AF%84%E5%A4%A7%E5%AD%B8/%E9%80%B2%E5%BE%B7%E6%A0%A1%E5%8D%80/buildings/ncue-baisha-entry-front-segment/qa/render-manifest.json)。
