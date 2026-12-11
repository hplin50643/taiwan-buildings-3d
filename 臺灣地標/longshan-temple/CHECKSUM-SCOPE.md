# 當前彩色入口校驗範圍

本次 SHA256SUMS 核對目前屋面側背補色入口、十組無字 WebP（完整圖與縮圖）、scene.blend、基本材料 3MF、重建／驗證程式與本次 QA；包含保留原位元組的 model.stl、build_model.py、palette.json、export_appearance.py。校驗表不自含，外層精確交付清單綁定其大小與 SHA256／Git blob SHA。

歷史 SHA256SUMS.txt、FREEZE-MANIFEST.json、PUBLICATION-SUPPLEMENT-MANIFEST.json 與先前前面補彩的獨立報告保留，但對這次更新檔案不重新認證，不可當作新版本通過證據。歷史 previews/ 與 editable.blend 亦非目前彩色入口。

原官照、網頁快照、私人前後對比及隔離重建目錄不在公開包。補色以先前本機無字基準為底，保留移除字幕的修改；不能用較早有字渲染覆蓋本次圖片。

[模型說明](README.md) · [當前校驗表](SHA256SUMS)


## 轉檔與歷史取用

此版只更新圖檔格式及連結；14,620 頂點、29,236 面的模型與 13,366 面原屋瓦推估材色未變。未試印、不是現況測繪。安裝 Pillow 後執行 `python verify_display.py`，可驗證現行完整圖的解碼像素、縮圖、模型與 QA 檔案的資料校驗。

[轉檔證據](display/preview-proof.json) 綁定原圖 SHA、像素 SHA 和現行 WebP。舊的 10 張彩色 PNG 保存在轉檔前固定版本，舊 QA 的 PNG 雜湊核對該版本；更早的單色圖與舊校驗仍是獨立歷史檔。

- [back.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/back.png)
- [east.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/east.png)
- [entry-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/entry-detail.png)
- [facade-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/facade-detail.png)
- [front.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/front.png)
- [preview.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/preview.png)
- [rear.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/rear.png)
- [roof-detail.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/roof-detail.png)
- [top.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/top.png)
- [west.png](https://github.com/hplin50643/taiwan-buildings-3d/blob/e3f38f6a1b3327fde48fe6734b94faf054239eee/%E8%87%BA%E7%81%A3%E5%9C%B0%E6%A8%99/longshan-temple/west.png)
