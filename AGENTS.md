# Houdini FX Wiki：Codex 維護規範

## 專案與界線

這是繁體中文個人 Houdini FX Wiki。使用 GitHub Pages + Material for MkDocs，免費靜態網站，不使用付費 API、資料庫、遠端圖片或分析追蹤。使用者指定的平台優先，不要改成 Sites、React 或其他主機。

## 開始工作

1. 先檢查 `git status`、README、此檔案與現有筆記，不覆蓋使用者未提交修改。
2. Windows PowerShell 的 `icm` 是 Invoke-Command 別名，使用 `icm.exe`。工作前執行 `icm.exe recall "Houdini FX Wiki 相關主題"`。
3. 若本機有 `C:/Users/arthu/.codex/RTK.md`，讀取並遵守其命令包裝規範；不要把本機檔案內容或記憶資料庫放到網站。
4. 憑證與網路錯誤需區分沙箱限制，不可把 token 印出、寫入檔案或提交。不能確認時明確回報。

## 架構

- `mkdocs.yml`：主題、搜尋、圖片放大、Markdown extensions、建置 hook。
- `docs/notes/<category>/`：唯一的筆記來源；可任意新增巢狀子資料夾。
- `data/categories.yml`：最上層分類的顯示順序及名稱。
- `hooks/wiki.py`：讀取 metadata，產生 nav、首頁清單、統計及分類索引；只在記憶體中轉換頁面，不回寫 Markdown。
- `hooks/vex.py`：VEX 語法高亮 lexer；不是 VEX 編譯器。
- `docs/assets/images/<note_id>/`、`docs/assets/attachments/<note_id>/`：本地圖片與附件。
- `templates/note.md`：可省略章節的統一模板。
- `templates/project-review.md`：每個作品的專案 Review 模板，作為效果清單與總入口。
- `templates/project-log.md`：每個粒子、煙霧等效果的獨立圖文模板。
- `scripts/validate_notes.py`：metadata、識別碼、來源、連結與公開檔案檢查。
- `.github/workflows/pages.yml`：PR/push 建置；僅在公開核准 gate 開啟後部署 main。
- `.local/`、`inbox/`、`private/`、`.venv/`、`site/`：不得追蹤；原始對話與機密不得進入 docs。

## 收到新素材的流程

1. 理解截圖、程式碼與對話上下文。先記下 Houdini 版本、節點 context、operator type；看不清楚的欄位標為「待確認」。
2. 用 `rg` 搜尋名稱、aliases、note_id、node_type、VEX 函式與內容。已有同主題筆記就更新；不同 context 的同名節點可分篇並交叉連結。
3. 依實際 context 選分類：VOP 節點放 vop，獨立 VEX 技巧放 vex，TOP 節點放 pdg-top，Pyro 工作流程放 pyro；一個實際作品的製作過程放 project-log（網站名稱「專案製作紀錄」）。不要為同一文章在多分類複製內容，可在分類索引加連結。
4. 新筆記參照模板；必填 metadata，章節不必全填。訪客筆記不加入「VEX 對應寫法」「官方文件連結」「適用 Houdini 版本」「相關筆記」獨立章節。`created` 不變，實質更新才改 `updated`；使用使用者時區的日期。
4a. 僅 VOP 類型節點保留 `## Input` 與 `## Output` 獨立章節，放在 `.io-grid` 中；沒有確認的埠不要補造。非 VOP 節點不列 Input／Output 區塊，以運作原理與常用設定為主，必要資料流整併到原理說明。文章標題下不顯示分類、更新日期與核對狀態標籤；metadata 仍保留供維護與驗證。
5. 保留原文與個人實測資料。必要修正以追加說明或清楚的小範圍 diff 完成，不能整篇用 AI 摘要覆蓋。衝突內容需標明來源與版本。
6. 閱讀 SideFX 官方頁確認技術，不只看搜尋摘要。記錄 `sources`、`verified_on`、文件版本及實測版本。無法查證的內容標示待確認，不捏造參數、節點名稱、模擬結果或測試成功。
7. 不主動加入 VEX 對應寫法。若使用者明確提供或要求程式碼，放在相關說明中，並註明 context、Run Over、輸入、必要屬性與型別。Point、Primitive、Vertex、Detail 層級不能混淆；明確區分完整等價實作與概念示例。
8. 圖片使用本地相對路徑及描述性 alt。不得把示意圖當成 Houdini 截圖；清除公司名稱、帳號、專案路徑與敏感畫面後才公開。未取得素材時可省略圖片欄位。
8a. 整理實際作品時，先確認作品名稱、素材來源、版本及公開權限。保留作者自己的製作順序和失敗嘗試，用文字、節點截圖與結果圖交錯呈現；不得把參考教學的圖片或文字當成使用者作品，也不得編造未提供的製作步驟。
8b. 多元素專案先盤點全部素材，建立 `docs/notes/project-log/<專案代號>/index.md` 作為簡潔專案頁，可選本地封面與 MP4 影片；下方效果連結由同資料夾文章自動產生。再以 `particle-01.md`、`smoke-01.md` 等檔案分效果整理圖片與文字。素材可以分批加入；同一效果已有文章就更新。分類入口只顯示專案標題／縮圖，訪客頁面不可加入模板說明、檔案路徑、整理規則或不存在的範例內容。
8c. 專案效果筆記以每張截圖對應的製作原理與作用為主，文字保持簡短直觀。可自行調整的尺寸、倍率、門檻、幀數等數值通常不寫；只有數值本身是理解原理或重現關鍵時才記錄。避免逐一抄錄參數、描述截圖沒顯示什麼，或加入無助於理解效果的預覽設定。
9. 在提到節點的地方直接連結本站筆記，同篇重複提及也要連結；流程箭頭與節點實例名稱也需能點入對應介紹。自訂名稱依真實 context 對應，參數名稱不誤連成節點。以 `scripts/check_node_links.py` 輔助稽核，短名稱與截圖框選仍需人工對照。不產生頁尾「相關筆記」區塊。新增子目錄會自動加入 nav；新增最上層分類需更新 categories 並建立 index。
10. `status` 清楚區分官方核對、待實測、實測確認或待確認。`favorite` 只代表作者選定常用，不代表瀏覽統計。

## 驗證與部署

在專案虛擬環境執行（Windows 使用 `.venv/Scripts/python.exe`；其他平台使用 `.venv/bin/python`）：

```text
python scripts/validate_notes.py
python -m unittest discover -s tests -v
python -m mkdocs build --strict
python scripts/check_site.py
```

如果改動 hook、依賴、CSS 或搜尋設定，另做瀏覽器驗證。程式碼建置成功不代表 Houdini 範例已實測。

提交前查看完整 diff 與待追蹤檔案，排除 token、密碼、私鑰、帳號設定、公司素材、原始聊天個資與大型模擬檔。掃描工具只提供輔助，不保證查出全部機密。

先確認 remote 與分支。可為工作建立 `codex/` 分支並提交；若使用者已授權本次更新部署且內容位於已批准公開範圍，可推送 main，觀察 Actions 與 Pages 結果。不要只報告 push 成功就宣稱部署成功。

**首次公開、private → public 或新增敏感素材時，須先提供內容清單、預覽與權限範圍，取得使用者確認。** 不得自行開啟 `PAGES_PUBLIC_APPROVED`，除非已取得對應公開批准。日後一般筆記更新若已授權，不重複要求同一權限。

## ICM 持久記憶（專案要求）

在回覆前，符合任一條件就存記憶：解決錯誤 → `errors-resolved`（high）；架構決定 → `decisions-houdini_note`（high）；使用者偏好 → `preferences`（critical）；重要工作完成 → `context-houdini_note`（high）；約 20 次工具呼叫仍未儲存 → 進度摘要。用 `icm.exe store -t TOPIC -c DESCRIPTION -i IMPORTANCE`，錯誤可加 `-k keyword1,keyword2`。

不儲存瑣碎資訊、建置 log、git 狀態或已存在 CLAUDE.md 的內容。若系統未安裝 ICM，誠實回報，不偽稱完成記憶操作。
