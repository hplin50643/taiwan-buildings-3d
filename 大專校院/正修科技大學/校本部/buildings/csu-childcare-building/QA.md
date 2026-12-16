# 正修科技大學幼兒保育館｜驗證界線

本地完整外觀近似，2024含PV版；不是2026現況、測繪或實印認證。獨審綁定交付core與五圖hash，見`qa/independent-appearance-review.json`；此檔的限制與條件同樣適用。

- STL SHA256 `18e3cab69f26bde1e94b0c792116d83b95c27759f85940fb9583fa9e314bd46b`。
- 原始二進位三角：33,528面、16,554精確座標頂點；只做相等座標索引，無修補/平滑/刪零面/輪廓取整。
- 非有限值、零面積、重複面、非二面邊、反向邊、頂點link失敗及法線非正向：全0。單連通閉合殼、方向一致、正體積 1494739.525287 mm³。
- 展示包圍盒 [270.0, 84.0, 144.0] mm，非真實建築測繪尺度。
- 全局0.2mm截層＋最高點下0.001mm，共720層；輪廓有效且全部正連通區保留-0.4mm侵蝕後面積；零薄特徵豁免。這是截層連通區門檻，不是每個附著細節最小厚度保證。
- 六個局部截面、9個實體／10個空氣點、六個原始mesh射線厚度樣本通過。開放階梯／屋頂分層／PV下及入口格架負空間未被填實。實際數值見`qa/feature-validation.json`。
- PV附著表面格線名義寬0.35mm，可能無法用常見噴嘴保留；窗／PV細格和屋頂支架是近似加厚。射線樣本不是全局最小值。
- 高於底面且向下超45°的面 4,665 個，面積 20774.996 mm²；階梯、挑簷、格梁、PV、弧頂需支撐/方向/材料評估，未實印、不承諾免支撐。
- 3MF逐三角座標與STL精確同序；8色逐面指定。lib3mf strict讀取0警告，manifold/oriented檢查通過；實際修改單一材質含alpha、寫出並讀回，其他材質與指派保留。3MF writer六位小數回讀幾何最大誤差 1.52587890625e-05mm，非虛稱無誤差。
- Blend原mesh、材質名稱/線性RGB/alpha與3MF相符；實際修改一頂點及一材質，儲存重開，其他頂點與材質不變。交付Blend無外部資產/嵌入腳本；STL無色/無透明，交付材質均不透明。
- 五張1200px圖皆由交付mesh、固定CPU Cycles種子實際渲染。重開Blend後front PNG精確一致；新目錄重建core四檔＋五PNG共九檔逐bytes一致，見`qa/isolated-rebuild.json`。
- 初版曾發現兩個離散小件及4個薄截層；已以幾何連接/端部加厚修正並全重跑，而非排除失敗層或修補輸出STL。初始前面手向亦已校正；最終獨審只適用當前hash。
- 51檔來源checksum驗證、74份校內Git blob身份及legacy126份全文別名掃描已核；第三方照片/HTML未放包。版界／署名／引用見SOURCES，原照片不受模型LICENSE覆蓋。

## 現行展示圖與校驗

5 張原尺寸無失真 WebP 與原 PNG 的 RGBA 完全一致。現行檔案見 [SHA-256 清單](CHECKSUMS.sha256) 與 [WebP 像素、檔案及原 PNG 摘要](webp-preview-proof.json)。隔離重建仍核對 4 個核心檔、5 張原 PNG 編碼及現行 WebP 像素；場景重新開啟也仍核對正面原 PNG 摘要。

原 `qa/isolated-rebuild.json`、`qa/render-manifest.json` 等保留舊發布版的原 PNG 位元證據，不作現行檔案清單。見 [原發布版 SHA-256 清單](https://github.com/hplin50643/taiwan-buildings-3d/blob/fcb512c2d0bcde86e384e9cf899753555f62259f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%AD%A3%E4%BF%AE%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/csu-childcare-building/CHECKSUMS.sha256) 與 [歷史重建紀錄](https://github.com/hplin50643/taiwan-buildings-3d/blob/fcb512c2d0bcde86e384e9cf899753555f62259f/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%AD%A3%E4%BF%AE%E7%A7%91%E6%8A%80%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/csu-childcare-building/qa/isolated-rebuild.json)。
