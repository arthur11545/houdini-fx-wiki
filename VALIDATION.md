# 初次建置驗證紀錄

日期：2026-12-16（Asia/Taipei）。

## 本機自動檢查

- Python 虛擬環境已建立，完整依賴版本記錄於 requirements.txt。
- `validate_notes.py`：10 篇筆記，0 個錯誤。
- `unittest`：5 項通過，涵蓋 metadata、巢狀分類、雙向相關連結、首頁統計與 VEX token 高亮。
- `mkdocs build --strict`：成功，沒有 MkDocs 建置警告。
- `check_site.py`：頁面／本地資源檢查通過，搜尋索引包含 218 個頁面與章節項目。
- 常見憑證格式掃描未發現 token 或私鑰；ignored 本機資料未加入版本控制。

Material 套件會印出關於未來 MkDocs 2.0 的相容性公告；這不是此次建置錯誤。本專案使用已鎖定的 MkDocs 1.6.1。

## 瀏覽器檢查

- 桌面：三欄導覽、深色首頁與文章顯示。
- 手機模擬寬度 390 px：首頁排版與側欄展開／收合。
- 平板模擬寬度 820 px：分類卡片與內容排版。
- 淺色／深色模式切換可用。
- 中文「點雲」與英文 `primuv` 搜尋均回傳結果。
- VEX 程式碼呈現型別、函式及屬性高亮；點擊複製後顯示「已複製」。
- SVG 示意圖可開啟放大視窗並關閉。

使用瀏覽器 viewport 模擬，沒有在實體 iPhone／iPad 上測試。剪貼簿 API 讀回內容未能確認，但瀏覽器已顯示複製成功提示。

## 技術內容界線

十篇初始內容均附 SideFX 官方來源與核對日期。Houdini 場景、VEX cook、模擬結果及不同 Houdini 版本仍待實測；網站測試不代表 FX 技術場景已驗證。

## 發布界線

首次提交先保存至私人 Repository。Pages 的 deploy job 需公開 Repository、main 與 `PAGES_PUBLIC_APPROVED=true`；首次公開內容批准之前保持關閉。
