---
title: 筆記規範
---

# 筆記規範

## 檔案位置

筆記放在 `docs/notes/<category>/<slug>.md`。檔名使用小寫英文與連字號；內文用繁體中文，Houdini 專有名詞保留英文。

可建立更深的資料夾，例如 `notes/sop/attributes/`；建置時自動加入可收合子目錄。新增最上層分類時，同步修改 `data/categories.yml` 並新增該分類的 `index.md`。

## Metadata

必填：`title`、`note_id`、`category`、`summary`、`created`、`updated`、`status`。`note_id` 是永久且唯一的識別碼，移動檔案後仍應保留。

- `aliases`：舊名、中文別名、函式名稱，協助 AI 判斷是否重複。
- `sources`：官方來源網址。
- `verified_on`：實際核對官方來源的日期。
- `favorite: true`：顯示在首頁常用筆記。

`updated` 只在內容有實質改變時更新，避免單純重新建置洗掉排序。初始範例在同日建立，因此最初的新增與更新清單可能相同。

## 章節與程式碼

模板在專案的 `templates/note.md`。章節可省略，不要為填滿欄位編造內容。需要連到其他節點時，在解說處直接連至本站筆記；官方來源保留在隱藏的 `sources` metadata。若特定文章確實需要程式碼，可在相關說明中使用 `vex` 或 `python` code fence。

筆記以運作原理與常用設定為主。僅 VOP 類型保留分開的 Input／Output 章節；其他節點把必要資料流寫進原理，不列獨立輸入、輸出區塊。分類、日期與核對狀態保留在 metadata，文章標題下不顯示這些標籤。

```python
# 可貼入 Houdini Python Shell；這只是讀取目前版本的示例。
import hou
print(hou.applicationVersionString())
```

VEX 程式碼必須說明執行環境、Run Over、輸入順序與必要屬性。未執行過的範例標記「待實測」。

## 圖片與附件

圖片存 `docs/assets/images/<note_id>/`；附件存 `docs/assets/attachments/<note_id>/`，使用相對路徑連結，避免磁碟絕對路徑。圖片要有說明；新圖片用新名稱，避免覆蓋原始素材。

保留未整理或含個資的原始資料到被忽略的 `inbox/` 或 `private/`，不要放進 `docs/`。所有 `docs/` 內的檔案都可能被發布，即使沒有目錄連結。

## 內容核對

先找原筆記，再新增資料。區分「官方文件」「個人實測」「推測／待確認」，保留原始使用者觀察；若有衝突，追加修正說明而非靜默刪除。

## 發布

提交前執行內容驗證、測試及嚴格建置。首次公開或公開權限改變必須確認；已核准的公開範圍內，之後推送 `main` 會由 GitHub Actions 自動更新網站。
