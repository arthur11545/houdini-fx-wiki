---
title: Color
note_id: sop-color
category: sop
node_type: sop/color
aliases: []
tags:
- Houdini
- Demon
summary: 在指定層級建立或修改顏色屬性 Cd。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/color.html
---

# Color

**Context／Operator：** `sop/color`

在指定層級建立或修改顏色屬性 Cd。

## 運作原理

可指定固定顏色、隨機顏色，或依其他屬性經 Ramp 對應顏色；Cd 是幾何屬性。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要上色的幾何。

</div>
<div markdown="1">

## Output

- 帶有指定層級 vector Cd 的幾何。

</div>
</div>

## 使用重點

- Class 決定 Cd 寫在 Point、Primitive、Vertex 或 Detail。
- Color Type 選擇固定、隨機或屬性映射。

## Demon 專案中的用法

為前射發光粒子設定橘色 Cd；完成後再整理需要輸出的屬性。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Color 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-20_01-00-54.png)

## 注意事項

寫入 Cd 不會自動建立發光材質；渲染材質仍須讀取這個屬性並設定發光。
