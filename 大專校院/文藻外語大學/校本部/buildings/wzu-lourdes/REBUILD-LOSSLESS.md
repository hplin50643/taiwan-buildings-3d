# 無損展示圖與重建驗證

現行縮圖不變；點選可開啟 1200 × 900 的無損 WebP。完整 RGBA 像素、原 PNG 檔案與 WebP 位元分別有 SHA-256，見 [驗證清單](FULL-WEBP-PROOF.json)。

- 先執行 `sha256sum -c CONTINUOUS-MULLIONS-SHA256SUMS` 核對現行檔案，再用 Pillow 執行 `python verify_full_webp.py` 核對圖檔與像素。這些檢查不修改交付檔案；根 `SHA256SUMS` 屬歷史版本，不在現行目錄執行。
- 要驗證已交付的 Blender 場景，可把這個目錄複製到暫存目錄，再用 Blender 4.3.2 執行 `blender -Y --factory-startup -b -t 2 --python-exit-code 1 --python verify_continuous_scene_lossless.py`。驗證碼比較重新產生並清理非視覺 metadata 後的預覽 PNG 與[原簽章](qa-continuous-walls/render-manifest.json)的 SHA-256；不必有交付的 PNG。
- 要驗證所有角度，解開同目錄的 `rebuild-continuous-mullions.zip` 到新的暫存目錄，建立 `qa-continuous-walls/`，使用原 ZIP 內說明重建材色、3MF、場景及十個 PNG。完成後在現行目錄執行 `python verify_full_webp.py --native-dir <暫存目錄>`。不要在正式目錄直接執行原渲染程式，避免覆寫歷史簽章或場景。
- [改圖前的現行交付](https://github.com/hplin50643/taiwan-buildings-3d/blob/196e34f469420854fb8756a0b7a4c417a8540d51/%E5%A4%A7%E5%B0%88%E6%A0%A1%E9%99%A2/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-lourdes/README.md)保留十張原 PNG、原工具及當時簽章；[更早的歷史校驗](https://github.com/hplin50643/taiwan-buildings-3d/blob/5187c909284fde70d4cb66d1dac7387f8aee34ff/%E6%96%87%E8%97%BB%E5%A4%96%E8%AA%9E%E5%A4%A7%E5%AD%B8/%E6%A0%A1%E6%9C%AC%E9%83%A8/buildings/wzu-lourdes/SHA256SUMS)仍保持原樣，其 PNG 不代表現行補色。上列 ZIP 與模型檔未因改圖而更動。
