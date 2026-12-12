# 現行及歷史校驗

- [現行完整校驗表](CONTINUOUS-BANDS-SHA256SUMS)：執行 `sha256sum -c CONTINUOUS-BANDS-SHA256SUMS`；Pillow 核對無失真全圖，可執行 `python verify_lossless_webp.py --strict-retired`。
- [同材端返 PNG 交付快照](https://github.com/hplin50643/taiwan-buildings-3d/tree/6ceb603d3921c6ad4d7379d619a00f6a66d2df2d/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-juxian)：簽核時的十張原 PNG、場景檢驗程式與重建 ZIP 原樣保留；現行保留的 QA 內舊 PNG 路徑是該歷史證據。
- [早期無文字彩色套件](https://github.com/hplin50643/taiwan-buildings-3d/tree/5187c909284fde70d4cb66d1dac7387f8aee34ff/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-juxian)：根 `SHA256SUMS`、舊 QA 和過往繁中 README 屬此歷史階段，不在現行目錄對舊根 PNG 路徑執行。保留的單色預覽另有原始語意。
- 在獨立副本執行原渲染程式產生暫存 PNG；現行場景驗證比對原簽 render-manifest 的精確 PNG SHA-256，不讀取交付目錄的 PNG。可執行 `python verify_lossless_webp.py --fresh <重繪目錄>` 逐張確認。重建 ZIP 為原封存，使用其原驗證時先讓原渲染入口產生 preview.png。未改模型、顏色或試印狀態。
