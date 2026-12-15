---
title: Wedge
note_id: top-wedge
category: pdg-top
node_type: top/wedge
aliases: [參數變體, wedgeindex]
tags: [PDG, TOP, 參數測試]
summary: 產生帶有不同參數屬性的 work items，批次比較效果。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・流程待實測
houdini_version: '官方線上文件 22.0；自 17.5 提供；實測待確認'
verified_on: 2026-12-16
favorite: false
related: [top-rop-fetch, pyro-clustering]
sources:
  - https://www.sidefx.com/docs/houdini/nodes/top/wedge.html
---

# Wedge

## 節點名稱

**Wedge** · TOP `wedge`。本篇討論 PDG/TOP 工作流程，與舊式 Wedge ROP 分開理解。

## 簡單理解

把「試幾組不同參數」變成可管理的工作項目，例如不同 seed 或煙霧發射量。

## 運作原理

Wedge 產生具有不同 attribute 值的 work items；下游 render/cook 節點才執行作業。值可由範圍、清單或隨機方式產生。[官方說明](https://www.sidefx.com/docs/houdini/nodes/top/wedge.html)

## Input / Output

可接受上游 work items；輸出帶有變體屬性的 work items，不是直接輸出 SOP 幾何。

## 參數說明

| 項目 | 用途 |
| --- | --- |
| Wedge Count | 變體數量 |
| Wedge Attributes | 要變動的屬性、型別與取值方式 |
| Target Parameter | 將值指定到場景參數，供執行時覆寫 |
| wedgeindex | 同一 Wedge 節點內識別變體的索引 |

## 常用節點搭配

`Wedge → ROP Fetch`。以 Local Scheduler 執行小量測試即可，不需付費雲端服務；實際 Houdini 工作仍受本機授權與資源限制。

## 實際應用

先建立三組 seed 變體，讓 ROP Fetch 各輸出一張測試圖或一份幾何。檔案路徑加入變體識別及 frame，確認三份結果不會互相覆蓋。

## 注意事項

- **Pull**：場景參數以 `@attribute` 讀取目前 work item；離開 PDG 執行情境時要另行考慮預設值。
- **Push**：透過 Target Parameter 在執行時覆寫目標參數。
- Wedge 只建立變體；先確認下游有使用該屬性。
- VEX 不直接等價於 TOP 的排程行為，因此不附偽等價 VEX。

## 官方文件連結

- [Wedge TOP](https://www.sidefx.com/docs/houdini/nodes/top/wedge.html)

## 適用 Houdini 版本

官方線上 Houdini 22.0 文件，2026-12-16 核對；文件標示自 17.5 提供。實際參數介面與範例場景待確認。
