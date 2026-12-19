---
title: ROP Fetch
note_id: top-rop-fetch
category: pdg-top
node_type: top/ropfetch
aliases: [ROP 排程, 模擬批次]
tags: [PDG, TOP, ROP, Cache]
summary: 把既有 ROP 的 cook 或 render 工作接入 PDG 排程。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・流程待實測
verified_on: 2026-12-16
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/top/ropfetch.html
---

# ROP Fetch

## 節點名稱

**ROP Fetch** · TOP `ropfetch`。

## 簡單理解

把已設定好的 ROP 交給 PDG 執行，讓它成為可排程、可追蹤輸出的工作。

## 運作原理

可執行目前或外部 `.hip` 中的 ROP 節點／網路，依 frame 設定產生 work items。也可把多個 frames 合併成同一個 batch job，減少重複載入場景的成本。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 項目 | 說明 |
| --- | --- |
| work items | 上游工作項目與相依關係 |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| work items | 執行 ROP 的工作項目 |
| 檔案記錄 | PDG 辨識到的輸出檔案 |

</div>
</div>

## 參數說明

| 設定 | 檢查重點 |
| --- | --- |
| ROP Path | 是否指向正確的 ROP |
| Frame Range | 要產生的 frame 範圍 |
| Batch 設定 | 是否把連續 frames 放在同一 job |
| Scheduler | 使用哪個本機或農場排程器 |
| Output 參數 | PDG 是否能正確找到輸出檔案 |

## 常用節點搭配

Wedge 產生不同設定，ROP Fetch 負責執行。先單獨測試目標 ROP，再接 PDG，較容易定位問題。

## 實際應用

批次輸出多組模擬 cache 或測試 render。先從短 frame range 和單一 work item 開始，確認輸出後再增加變體。

## 注意事項

- 具有時間相依性的模擬通常需要在同一工作內依序算幀；不要直接把每幀當成互相獨立的模擬。
- 輸出路徑要包含變體識別，避免不同 work items 覆寫同一檔案。
- 自訂 ROP 的輸出未必會自動被 PDG 辨識，需核對 output parameter 或官方的輸出記錄機制。
- 不提供聲稱等價的 VEX，因為這是工作排程節點。
