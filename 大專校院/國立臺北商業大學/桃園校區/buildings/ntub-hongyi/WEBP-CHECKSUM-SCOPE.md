# 展示圖與校驗範圍

- [現行校驗表](CONTINUOUS-CAPS-SHA256SUMS)：在本目錄執行 `sha256sum -c CONTINUOUS-CAPS-SHA256SUMS` 核對原模型、現行 PNG 和本次新增檔。共用封面和各圖對應記錄在[展示圖校驗](display/preview-proof.json)，安裝 Pillow 後執行 `python verify_display.py`。
- 展示用 WebP 與可點開的原尺寸 PNG 分開。現行場景驗證程式會逐位元組核對 `preview.png`，原渲染清單也綁定十張 PNG，所以本次保留全部原 PNG；現行渲染清單和模型均未改。
- [展示圖更新前的原 PNG、模型和校驗](https://github.com/hplin50643/taiwan-buildings-3d/tree/6632f66b11b993e5dace92c6b9a3fe931148318a/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E5%9C%8B%E7%AB%8B%E8%87%BA%E5%8C%97%E5%95%86%E6%A5%AD%E5%A4%A7%E5%AD%B8/%E6%A1%83%E5%9C%92%E6%A0%A1%E5%8D%80/buildings/ntub-hongyi)保留在固定提交。舊 `SHA256SUMS`、`README.zh-TW.md`、`previews/` 與前版 QA 仍屬歷史證據，不用來驗證新版圖檔。
- 重繪請在隔離資料夾用 Blender 4.3.2 執行原程式，放入原網格和色盤並建立空的 `qa-continuous-walls/`。用 `python verify_display.py <重繪資料夾>` 對照；不要覆寫已交付原圖。只有雙塔帽局部材色有證據或標示為同材質推論，未試印。
