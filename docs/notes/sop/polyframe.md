---
title: PolyFrame
note_id: sop-polyframe
category: sop
node_type: sop/polyframe
aliases: []
tags:
- Houdini
- Demon
summary: 依幾何建立法線、切線與副切線屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/polyframe.html
---

# PolyFrame

**Context／Operator：** `sop/polyframe`

依幾何建立法線、切線與副切線屬性。

## 運作原理

按 Style 從邊、曲面或 UV 推導局部方向。輸出向量已正規化，但要互相垂直仍須確認 Make Frame Orthogonal。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要建立局部方向的幾何；使用 UV Gradient 類型時還需要對應 UV。

</div>
<div markdown="1">

## Output

- 帶有啟用之 normal、tangent、bitangent 向量屬性的幾何。

</div>
</div>

## 使用重點

- Style 決定方向的計算方式。
- Tangent Name 等名稱決定實際寫出的屬性。

## Demon 專案中的用法

把曲線 Tangent Name 設成 `N`，讓下游用這個向量作為沿線前進方向或纏繞旋轉軸。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 PolyFrame 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_15-01-39.png)

## 注意事項

此處的 N 被用來存曲線切線，不能僅憑屬性名稱就把它當成表面法線。
