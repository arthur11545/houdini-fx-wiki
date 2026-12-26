---
title: Split
note_id: sop-split
category: sop
node_type: sop/split
aliases: []
tags:
- Houdini
- Demon
summary: 把符合條件與不符合條件的幾何分成兩路。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/split.html
---

# Split

**Context／Operator：** `sop/split`

把符合條件與不符合條件的幾何分成兩路。

## 運作原理

依 Group 和 Group Type 選取點或 Primitive，再分送到兩個輸出；Invert Selection 可交換兩組意義。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要分組的幾何。

</div>
<div markdown="1">

## Output

- 輸出 1：符合 Group 的部分，未開啟 Invert Selection 時。
- 輸出 2：其餘部分。

</div>
</div>

## 使用重點

- Group 指定群組或屬性條件。
- Group Type 明確指定 Points 或 Primitives。

## Demon 專案中的用法

場景火星用 Points 條件 `@P.z>0` 分成前景與後景，供兩路分別算圖。

[查看製作流程](../project-log/demon/environment-sparks.md)。

![Demon 專案中 Split 的節點或設定畫面](../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-35-35.png)

## 注意事項

前後景是此場景按 Z 位置劃分的結果，並非自動依相機深度分類。
