# 圖鑑與預覽發布工具

## WebP 預覽發布與校驗

從儲存庫根目錄執行。WebP 工具需要支援 WebP 的 Pillow。發布清單記錄原始 PNG、全尺寸無失真 WebP 及兩者共用的 RGBA 摘要。

```sh
python tools/verify_webp_publication.py
python tools/verify_webp_publication.py --verify-originals
```

第一個指令逐張檢查發布版 WebP 的檔案雜湊、尺寸和 RGBA，並拒絕發布樹中的 `.png` 路徑。第二個指令另外從本機 Git 的固定提交讀取原始 PNG，比對兩種格式解碼後的像素，並核對原始文件的雜湊。

用 `--package <套件路徑>` 限定要核對的預覽。發布前可用 `--git-index` 核對已暫存的 Git 物件，或以 `--git-ref <提交 ID>` 核對已提交的發布樹。

重建時，將套件原本的預覽指令交給 `rebuild_webp_previews.py`。暫存副本內可由原渲染器產生中間 PNG。工具逐張比較新出圖和 WebP 的尺寸、RGBA 及所支援的中繼資料，再將 WebP 和校驗紀錄寫到指定的新目錄。套件與交付模型檔可直接作為輸入。

```sh
python tools/rebuild_webp_previews.py "大專校院/國立東華大學/壽豐校區/buildings/ndhu-education-courtyard-bell-pavilion" \
  --preview previews/front.png --output-dir ndhu-preview-webp \
  -- blender -b -P render_preview.py
```

可重複指定 `--preview`。要核對新重建和既有發布版的像素，加入 `--publication-manifest tools/webp-publication.json`，並使用該套件指定的渲染環境。要執行固定版本的重建，在本機已有該 Git 提交時加入 `--rebuild-from-ref <完整提交 ID>`。

### 歷史 QA

核對原始 PNG 位元組、IDAT、中繼資料、舊文件或完整發布清單時，依套件的歷史紀錄選擇固定提交。預設為發布清單記錄的 [原始版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/a869584a4471594662703eb3fbfd2ce671f7b948)。

可在 [清單遷移前的版本](https://github.com/hplin50643/taiwan-buildings-3d/tree/cd2d74ae328e36a5ba7171a5112e5b37cd0738db) 讀取當時各套件的完整 `SHA256SUMS`，包含已失效或無法對應現行資產的舊 PNG 記錄。這些記錄可用來追查舊版的校驗結果。

從儲存庫根目錄執行以下形式的指令，用套件文件記載的原始 QA 指令替換 `<QA 指令與參數>`。Windows 可在 WSL 內執行，用 `--scratch-parent /tmp` 指定區分大小寫的暫存空間。

```sh
python3 tools/run_historical_qa.py "<套件路徑>" --scratch-parent /tmp -- <QA 指令與參數>
```

工具會把完整套件與 `--dependency` 指定的其他路徑還原到暫存空間，其中包含該版本的 QA 壓縮檔。預設從套件根目錄執行，可用 `--cwd` 指定另一個已還原的儲存庫相對路徑。可用 `--ref <完整提交 ID>` 或 `--source-git <本機 Git 儲存庫>` 選用另一個本機歷史版本。已備妥本機 tar 或 ZIP 時，也可用 `--archive <封存檔>` 搭配 `--archive-sha256 <SHA-256>`，封存內需使用儲存庫相對路徑。請執行可信任的 QA 指令。

## 校園主圖鑑發布檢查

新增模型不能只把連結附在 README 頁尾的「新增」紀錄；已列入主圖鑑後也不要再附同件頁尾卡片。使用本工具把缺少的卡片補進學校／校區**頂部現行主圖鑑**，再執行檢查；歷史批次清冊、模型本體與來源不會改寫。

```sh
# 新模型檔案及 model-packages.json 現行件數準備完成後：
python tools/school_gallery.py --sync
python tools/test_school_gallery.py
python tools/school_gallery.py --check --report navigation-check.json
# 檢查 diff，再提交與發布；--check 失敗時不可宣稱導航核對通過。
```

- 套件以 `buildings/<slug>` 為單位，不把 appearance、歷史版本、parts 或 QA 中的 STL 重複計件；另涵蓋臺灣地標與國衛院既有分類。路思義教堂也提供東海校級入口，但全庫只計一件。
- 主圖鑑可能是空行分隔的連續表格群、標題／圖片／下載多列，或原有非表格目錄；不把同模型正背視圖當兩件，不為格式一致而改寫完整原目錄。
- 相鄰碎片表格合併為每列三個模型；新增先填滿前列，再接下一列，僅末列可留白，不再每次另開空表格。同欄標題、圖片、下載、來源與限定文字一起保留；同模型正背視圖留在同一卡，不當兩件。模型內特選製造版連結與預覽不換版。未交付提示保留在表格後，不充作模型。
- 不跨文字／章節邊界合併；原有單一多視角表格及完整非表格目錄保留。無法確定同欄關聯的特殊表格不自動轉換。`--check` 會拒絕可安全整併卻仍分散的相鄰圖鑑。
- 首頁只維持地點入口；校級總圖鑑位於 [大專校院](../大專校院/README.md)。兩頁都，不再附加「最新新增／最近新增的建築物」逐件區段；新模型放入所屬學校與校區主圖鑑。`--check` 會拒絕這類首頁區段復發，不影響「新增大專校院圖鑑」正常總表。
- 新增卡片採用已發布的 WebP 預覽，優先選擇既有外觀版的同視角。特別製造衍生版保有對應的預覽版本。
- 採用等寬表格的主圖鑑在 `--sync` 後仍維持等欄寬與統一縮圖。同一表格的縮圖使用相同顯示寬度及 4:3 比例。從舊 Markdown 表格同步時，既有欄寬與圖片檢查仍可使用。
- 已在主圖鑑的模型又出現在「新增／補建」頁尾導航時，檢查會失敗。請直接更新主圖鑑，不要先 append 頁尾再期待工具刪除。既有詳細 `<details>`、獨立 QA／修版／歷史紀錄保留；來源、限制與 QA 必須留在模型詳頁，刪摘要前需人工核對。
- 檢查主入口套件集合、產生卡片唯一性、表格結構、相對圖／連結、預覽版本與現行統計。不是只搜尋整篇是否出現連結。
- 模型件數不等於獨立完整建築數，也不表示全校完成或實體試印通過。

## README 圖片表格

首頁、總覽圖鑑與單棟 README 的圖片表格使用 GitHub 支援的欄寬設定。原有 Markdown 連結與說明留在各格內。4:3 縮圖以 WebP 儲存，等比例縮放後置中補透明留白。

從儲存庫根目錄以支援 WebP 的 Pillow 更新圖片表格。可附上儲存庫相對路徑，限定這次更新的 README。

```sh
python tools/readme_table_layout.py README.md
python tools/validate_readme_galleries.py --root .
```

`docs/display/table-thumbnails/sources.json` 記錄衍生縮圖的來源及雜湊。同一來源可在多頁共用縮圖，尺寸已符合的圖可沿用原檔。舊版預覽會優先讀取經校驗的無失真 WebP，或從本機 Git 固定版本讀取原圖。本機缺少固定版本時，可用 `--fetch-pinned-images` 讀取該版本的 GitHub 圖片。更新後以 GitHub 的一般與窄螢幕版面檢查欄寬、縮圖及較長的標題。

## 既有模型補色

每棟的 `appearance/colors.py` 定義色票和逐面分區，`appearance/README.md` 記錄照片、材質資料與推定部位。產生器使用原有 `model.stl` 與 `scene.blend`，輸出彩色 3MF、Blender 場景和三個視角的 WebP。3MF 重讀後逐面核對座標與材質，Blender 按原面座標配對，再核對材質指派。

補色需要 NumPy、支援 WebP 的 Pillow，以及能讀取原場景的 Blender。從儲存庫根目錄執行，可一次指定多個已備妥色票的套件。

```sh
python tools/color_existing_model.py --blender /path/to/blender \
  "國家衛生研究院竹南院區/buildings/zhunan-family-dorm"
```

`appearance/materials.json` 記錄原 STL 雜湊、三角面數和各材質使用面數。實景只能支持部分側背時，配色說明會標明推定區。若缺乏本棟可辨色的實景，使用同期同地的比較建築時會列出名稱、來源與適用範圍。

## 稀疏 checkout

工具自動禁止 Git lazy fetch，避免為少量文字下載大量模型歷史。完整 Git index 用於路徑核對；未落地的 README 可從 Git 已有物件讀取。缺文字時可提供同版本 UTF-8 JSON `{ "repo/path/README.md": "原文" }`：

```sh
python tools/school_gallery.py --check --text-cache verified-text-cache.json
```

工具逐一核對缺少本機檔案的快取文字之 Git blob SHA-1 是否等於 index；不接受來源不符的文字。快取只是操作環境資料，不必提交。圖片路徑存在性不等於圖片解碼或瀏覽器呈現驗證，發布時應另外確認實際影像與介面。

## 固定首頁代表模型

`homepage-representatives.json` 是每校首頁代表模型／預覽路徑的明確選擇，不是最新模型清單。新增模型或更新件數時，必須保留既有代表；只有使用者明確要求更換，才同步修改此檔、`model-packages.json` 對應 `cover` 與大專校院圖鑑的圖片路徑。不要按新增時間、排序或校級圖鑑首張自動選圖。同一預覽路徑的圖片內容更新不視為更換代表模型。

`--check` 核對全部學校選擇、路徑存在性、兩個圖鑑入口（根目錄與大專校院）合計唯一圖片及 registry 一致性。衍生縮圖按來源對照表核對原先指定的圖片。`--sync` 保留首頁代表圖片的選擇。新學校未獲使用者指定代表圖時，鎖定清單與 registry 都必須明確記錄 `cover: null`、`status: "pending_user_selection"` 及既有校級 `gallery` 路徑。大專校院圖鑑只放一格學校文字連結／件數，標示「代表圖待指定」；不得先挑第一棟、借其他學校圖片或放模型預覽。`--check` 驗證兩份狀態一致、路徑存在、唯一文字卡與無圖（含 Markdown/HTML），不接受省略 cover 或 registry_cover 旁路。待指定標示須是卡片內以 `<br>` 分隔的獨立明文，卡片內容僅允許 `<br>` HTML 標籤，不可藏在註解或其他 HTML 包裝內；存在待指定學校時，工具對超出小型解析器範圍的 Markdown reference-image 語法採拒絕而非猜測。`--sync` 不會填入首頁代表或清除待指定狀態。待使用者明確指定後，才同步刪除兩份 pending status、設定兩份 cover 與首頁圖片；工具能驗證檔案一致性，不能機器證明使用者授權，仍須核對原始指示及變更差異。少數既有首頁與 registry 預覽路徑不同，清單以 `cover` 保存實際首頁選擇、`registry_cover` 保存既有 metadata，避免順手改動其他學校。

## 既有彩色模型的側背面補色

執行環境需要 NumPy、Pillow 和能開啟原始場景的 Blender。各模型的 `appearance/extended/colors.py` 指定來源和待補材質，並依原網格上的構件定義補色範圍。配色與來源記錄在同資料夾的 README。

```sh
python tools/extend_model_colors.py "國家衛生研究院竹南院區/buildings/zhunan-administration"   --blender blender --engine cycles
```

工具核對 3MF 的頂點座標、面序、既有配色和新材質，並把更新後的面材質對應至原 Blender 網格。輸出包括彩色 3MF、Blender 場景、三張 640 × 480 WebP、材質統計與 SHA-256 清單。
