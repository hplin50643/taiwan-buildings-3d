# 數位檢查索引

- [來源與預覽實看](source-appearance-review.json)：兩張原圖、限定七柱／六柱間／三門，四視圖及裁切說明。
- [建模摘要](build-geometry.json)：四種原型、十實例、八材質與估計尺寸。
- [STL、四十五組接觸與截面篩檢](geometry-validation.json)：柱原型2與弧簷2旗標保留，非真正FFF切片。
- [Core 3MF嚴格匯入／材質編輯](exchange-validation.json)：原型面序、面色、十實例變換及編輯重存量化。
- [乾淨重建](rebuild-validation.json)：同一套既有依賴，幾何、四STL與五3MF的SHA比較。
- [場景重開](scene-validation.json)：十網格物件、四原型、八材質、組裝變換，無原圖或外部庫。
- [渲染紀錄](render-manifest.json)及[PNG像素與metadata](preview-validation.json)。

本包數位驗證只支持有界外觀、幾何、配色及資產一致性；測繪精度、真機切片、支撐、實印、試合、膠合與全校完成均未聲稱。

## 使用既有工具重建

使用原報告記錄的 Python 依賴與 Blender 4.3.2，從儲存庫根目錄依[歷史 QA 操作方式](../../../../../../tools/README.md#歷史-qa)執行。原 PNG 的中繼資料清理與原始位元組校驗均在固定版本的暫存副本進行。

```sh
python tools/run_historical_qa.py \
  "大專校院/一貫道崇德學院/校本部/buildings/iktcds-curved-entrance-section" \
  --ref a869584a4471594662703eb3fbfd2ce671f7b948 \
  -- sh -ec '
    python source/build_model.py
    python source/build_exchange.py
    blender -b -P source/render_preview.py
    python source/sanitize_previews.py
    python source/verify_geometry.py
    python source/verify_exchange.py
    python source/verify_rebuild.py
    blender -b -P source/verify_scene.py
'
```

不同工具版本可能產生不同位元組。公開原模型源碼可在沒有實景照片與字型檔的環境重建。現行圖像校驗見[WebP 發布與校驗](../../../../../../tools/README.md#webp-預覽發布與校驗)。
