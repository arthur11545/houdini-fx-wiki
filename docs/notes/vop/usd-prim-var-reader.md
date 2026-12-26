---
title: USD Prim Var Reader
note_id: vop-usd-prim-var-reader
category: vop
node_type: vop/usdprimvarreader
aliases: []
tags:
- Houdini
- Demon
summary: 在材質裡讀取 USD primvar，讓物件資料驅動 shader。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/usdprimvarreader.html
---

# USD Prim Var Reader

在材質裡讀取 USD primvar，讓物件資料驅動 shader。

## 運作原理

依 Var Name 與 Signature 讀取 primvar，找不到或型別不符時使用 Fallback。本案將粒子顏色接到自發光色彩。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- `varname`：要讀取的名稱。
- `fallback`：無法讀取時的替代值。

</div>
<div markdown="1">

## Output

- `result`：讀回的數值；本案接至 [MtlX Standard Surface](mtlx-standard-surface.md) 的 `emission_color`。

</div>
</div>

## 常用設定

- Var Name 填 primvar 名稱，例如 `displayColor`。
- Signature 與來源型別一致；本案使用 Float 3。
- Fallback Value 定義資料缺失時的替代值。

![Demon 專案的 USD Prim Var Reader 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-45-04.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
