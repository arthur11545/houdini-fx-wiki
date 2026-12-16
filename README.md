# Houdini FX Wiki

正式網站：<https://arthur11545.github.io/houdini-fx-wiki/>

使用 **GitHub Pages + Material for MkDocs** 的個人 Houdini FX 技術筆記。繁體中文介面、深色／淺色切換、中文／英文全文搜尋、三欄文件版面、手機側欄、圖片放大、VEX／Python 高亮及複製按鈕。

網站的首頁統計、最近新增／更新、常用筆記與目錄，在建置時自動從 Markdown 產生。沒有資料庫、付費 API 或遠端圖片依賴。

## 本機環境

目前已在專案 `.venv` 安裝依賴。從 PowerShell 在專案目錄執行：

```powershell
.\.venv\Scripts\python.exe -m mkdocs serve -a 127.0.0.1:8000
```

瀏覽 [本機預覽](http://127.0.0.1:8000/)，Ctrl+C 停止。只能在此電腦開啟；公開上線後手機可直接使用 GitHub Pages 網址。

新電腦安裝 Python 3.10 或以上（CI 使用 3.12），然後：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS／Linux 改用 `.venv/bin/python`。不必啟用虛擬環境，因此不需要調整 PowerShell Execution Policy。

若舊 pip 不認得 Windows 的信任憑證，先執行 `python scripts/windows_ca.py`，再於安裝指令加入 `--cert .local/windows-ca.pem`。不要用關閉 TLS 驗證的方式解決。

## 新增／更新筆記

1. 先搜尋 `docs/notes/`，確認沒有相同節點或主題。
2. 複製 `templates/note.md` 到對應分類，使用英文小寫與連字號命名。
3. 更新 metadata：唯一 note_id、title、category、summary、日期、狀態與 Houdini 版本。正文欄位可自由省略。
4. 圖片放 `docs/assets/images/<note_id>/`，附件放 `docs/assets/attachments/<note_id>/`。使用相對連結，不把本機磁碟路徑寫進頁面。
5. `related` 填其他筆記 note_id，建置時自動產生雙向相關連結。
6. 想放到首頁常用區，設定 `favorite: true`。

`created` 保持建立日期；`updated` 在內容更新時改為當天。初始 10 篇在同一天建立，因此最初兩份最近清單可能相同。

新增子分類只需建立資料夾，可選擇附上 index.md。新增主要分類則更新 `data/categories.yml` 並建立 `docs/notes/<slug>/index.md`。分類索引用 `{{ category_notes }}` 自動產生清單。

### 專案製作紀錄

「專案製作紀錄」網站入口只顯示專案名稱與可選封面。每個專案放在 `docs/notes/project-log/<專案代號>/`，以 `templates/project-review.md` 建立 `index.md`：填入可選的本地 MP4 影片及封面，效果清單會依同資料夾文章自動產生。每個粒子、煙霧效果各用 `templates/project-log.md` 建立一篇圖文紀錄，圖片依文章 `note_id` 存到本地資料夾。整理方式與路徑規則只寫在 README 和 AGENTS，不放到訪客頁面。大型影片先壓縮並確認 GitHub Pages 限額；不要把原始大檔直接提交。

## AI 整理

未來把節點截圖、VEX、教學摘要或 ChatGPT 對話交給 Codex，請它先讀 `AGENTS.md`。規範要求去重、保留原文、管理附件、核對官方資料、補相關連結及建置測試。

原始素材與私人內容放在被 Git 忽略的 `inbox/` 或 `private/`。**docs 裡即使沒有連結的檔案也可能被發布。** 這是公開知識庫，不是私人雲端硬碟。

網站不需要 AI API；AI 整理由你自行使用的 Codex 進行，其帳號方案與網站免費架構分開。

## 驗證

```powershell
.\.venv\Scripts\python.exe scripts/validate_notes.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m mkdocs build --strict
.\.venv\Scripts\python.exe scripts/check_site.py
```

檢查涵蓋 metadata、重複識別、相關連結、圖片路徑、部分敏感檔案、建置連結、搜尋索引與靜態資源。不能取代人工公開內容審查，也不會執行 Houdini 範例。

## GitHub 與首次部署

Repository：[arthur11545/houdini-fx-wiki](https://github.com/arthur11545/houdini-fx-wiki)。使用者已於 2026-12-16 批准公開 Repository 與 GitHub Pages；Pages 使用 GitHub Actions 部署，公開批准開關已啟用。後續推送 main 會自動更新正式網站，實際部署結果可在 Actions 查看。

GitHub Free 的 Pages 使用公開 Repository。這表示 Markdown、圖片、維護文件及 Git 歷史也可被他人閱讀。公開前先依 `PUBLICATION_REVIEW.md` 確認內容與權限。

若 CLI 尚未登入，執行 `gh auth login --hostname github.com --web --git-protocol https`，在 GitHub 完成授權；不要把登入碼、密碼或 token 放進筆記。

確認公開後，由 Codex 完成以下工作：

1. 建立公開 Repository，或將已準備好的私人 Repository 改為公開。
2. 推送本地提交並設定 main 為預設分支。
3. Repository → Settings → Pages → Source 選擇 **GitHub Actions**。
4. Repository → Settings → Secrets and variables → Actions → Variables，建立 `PAGES_PUBLIC_APPROVED`，值設為 `true`。
5. 在 Actions 執行 **Build and deploy wiki**，確認 deploy 成功及 Pages 網址可存取。

Workflow 使用 GitHub 自帶的短期權限，不需要儲存 PAT。只有公開 Repository、main 分支與批准變數皆符合時才執行部署。Pull requests 只驗證。

## 日常發布與回復

檢查差異並提交修改後推送 main，即自動更新網站：

```powershell
git diff
git add docs data
git commit -m "docs: update Houdini notes"
git push origin main
```

若同時修改其他專案檔，明確加入該檔案，避免未檢查就 `git add .`。已發布內容需回復時，用 `git revert <commit>` 產生回復提交後推送，不強制改寫公開歷史。

## 依賴與免費範圍

`requirements.in` 是直接依賴範圍，`requirements.txt` 鎖定已安裝完整版本。更新時先在虛擬環境升級、重跑所有檢查及預覽，再執行 `python scripts/lock_requirements.py` 重建 lock file；不自動追最新版。MkDocs 鎖定 1.6 系列，不自動升級 2.x。

GitHub Pages、公開 Repository 與標準公開 Actions runner 使用免費方案，但仍遵守 [Pages 使用限制](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)。不要放大型模擬 cache，亦不啟用付費 Git LFS、付費 runner 或自訂網域購買。

## 初始內容

20 個分類、10 篇範例：XYZ Distance、Primitive UV、PC Open、PC Filter、Volume Gradient、VDB Advect Points、Connectivity、Wedge、ROP Fetch、Pyro Clustering。各篇提供官方來源與核對日期。只有原創 SVG 示意圖；未提供的節點截圖及模擬結果不會憑空生成。

技術內容已依官方線上文件整理，尚未在 Houdini 實際 cook／模擬。Python、Markdown、網站建置測試與 Houdini 技術實測是不同驗證層級。
