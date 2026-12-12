# 現行及歷史校驗

TOWER-CAP-FRONT只2原面，68→70色、3856中性、3926原三角，原無OBJ。SOURCE pending是固定階段快照；最終independent/DELIVERY另檔，不能取代最終hash驗證。qa/tower-cap-front-previous及舊FREEZE屬歷史；原工程與單色aliases保持。私參考不發布。

- [現行 SHA-256](SHA256SUMS) 包含模型、全尺寸無失真 WebP、展示縮圖及保留紀錄。執行 `sha256sum -c SHA256SUMS`，並以 Pillow 執行 `python verify_lossless_webp.py --strict-retired` 核對全尺寸 WebP 的檔案雜湊、尺寸與解碼 RGBA。
- 原 `render_color.py` 與場景不變。請於隔離副本重繪，PNG 只在暫存重繪目錄輸出；`python verify_lossless_webp.py --check-rendered <重繪目錄>` 核對重繪像素。重繪的時間等中繼資料可不同，不把 PNG 編碼位元組判為同一檔案。
- [無文字彩色 PNG 固定版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/bee13e64790f11103cdf68777941051a34e168a4/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-qiuzhen) 對應保留的 DELIVERY-QA、NO-TEXT-QA 與 display/preview-proof；這些檔案仍保有原位元組，內部 PNG 路徑是該版本的證據，不是現行可下載路徑。
- [塔帽補色原簽核版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/b5764ce88ce2cc24f9530908c9e2e6812d0c09b0/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-qiuzhen) 對應 TOWER-CAP-FRONT-FREEZE-MANIFEST 的原 README、原校驗表和原 PNG；該清單保持原位元組。
- [塔帽補色前的無文字版](https://github.com/hplin50643/taiwan-buildings-3d/tree/38caa43aef914829c7c7b59716926ab94d4c3f17/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-qiuzhen) 對應 qa/tower-cap-front-previous 下的舊校驗表與舊 QA；該資料夾的舊說明和別名仍作歷史紀錄。
- [更早彩色凍結版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/18b1d2f072f02770d3008be2b45f95abf78253be/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-qiuzhen) 對應 FREEZE-MANIFEST 與早期獨立視覺 QA，含當時的 PNG 及檔案雜湊，不與新版無文字預覽混用。歷史單色 `previews/` 與其原說明仍保留。模型、幾何、材色範圍與未試印限制不變。
