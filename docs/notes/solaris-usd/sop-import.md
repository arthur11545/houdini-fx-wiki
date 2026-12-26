---
title: SOP Import
note_id: solaris-usd-sop-import
category: solaris-usd
node_type: lop/sopimport
aliases: []
tags:
- Houdini
- Demon
summary: 將 SOP 幾何、粒子與體積轉為 USD 場景資料。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/sopimport.html
---

# SOP Import

將 SOP 幾何、粒子與體積轉為 USD 場景資料。

## 運作原理

將 SOP 幾何轉為對應的 USD prim 階層，也可帶入屬性作為 primvars。匯入路徑決定資料位於 Scene Graph 的哪個位置，後續材質與規則都依此選取。

## 常用設定

- SOP Path 選擇效果的最終輸出節點。
- Import Path Prefix 統一匯入階層，避免不同效果混在同一路徑。
- Bind Materials 決定是否保留來源材質；本案在 Solaris 另外指定材質。

## Demon 專案中的用法

煙霧放在 `/FX/volume`，角色粒子放在 `/FX/prt`，再分別接 [Material Library](material-library.md)。

![Demon 專案的 SOP Import 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-12-06.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
