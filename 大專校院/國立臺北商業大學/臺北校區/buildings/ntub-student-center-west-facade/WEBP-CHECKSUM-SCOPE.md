# 展示圖校驗與歷史

- **現行**：[SHA256SUMS](SHA256SUMS) 是此目錄目前公開檔案的 SHA-256。以既有 `python check_manifest.py` 確認；[展示圖證據](display/preview-proof.json) 另記像素雜湊、歷史來源 PNG 雜湊與現行 WebP 檔案雜湊。
- **前一版無字圖**：[固定提交的原始目錄](https://github.com/hplin50643/taiwan-buildings-3d/tree/44d0526cbd1d4e523f8ec4c5e6a20733f6e0438e/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%95%86%E6%A5%AD%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntub-student-center-west-facade) 包含此次轉換前的十張原始 PNG、兩種 README、校驗表及無字 QA。保留 NO-TEXT-QA.json 與 DELIVERY-QA.json 的原始位元組；其中圖檔 SHA 只對應此封存，不是現行 WebP 雜湊。
- **更早材色封存**：[原始材色提交](https://github.com/hplin50643/taiwan-buildings-3d/tree/18b1d2f072f02770d3008be2b45f95abf78253be/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%95%86%E6%A5%AD%E5%A4%A7%E5%AD%B8/%E8%87%BA%E5%8C%97%E6%A0%A1%E5%8D%80/buildings/ntub-student-center-west-facade) 含 FREEZE-MANIFEST.json 對應較早的展示圖、場景、QA 與 SHA256SUMS；不以較早的有字圖或場景核對現行 WebP。原單色 `previews/` 的四張歷史圖仍在。
- **重繪**：在獨立工作資料夾放入現行 `render_color.py`、`color-mesh.npz`、`palette.json`，以 Blender 4.3.2 執行 `blender -b --disable-autoexec -t 2 --python-exit-code 1 -P render_color.py`。渲染產生的 PNG 只作比較，不需放回此目錄。用 `python verify_display.py <重繪資料夾>`（需 Pillow）逐張比對原始尺寸與 RGBA 像素。縮圖用於瀏覽，點開全尺寸 WebP 可核對無損像素。
- **範圍**：只改展示圖及導覽，模型、著色指派、材色和重建程式的位元組不變。模型只涵蓋西側主立面的既有片段，只兩組雨遮前緣有局部色，後方為人工切面；不是全館或現況測繪，未實體試印。
