---
title: Sphere
note_id: sop-sphere
category: sop
node_type: sop/sphere
aliases: []
tags:
- Houdini
- Demon
summary: 建立球體或橢球表面，作為造型、散點或複製來源。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/sphere.html
---

# Sphere

**Context／Operator：** `sop/sphere`

建立球體或橢球表面，作為造型、散點或複製來源。

## 運作原理

依 Primitive Type 產生不同表示的球體；各軸 Radius 可以讓球面呈橢球形。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 通常直接由參數產生；可選輸入幾何供估算球體範圍。

</div>
<div markdown="1">

## Output

- 指定表示類型的球體幾何。

</div>
</div>

## 使用重點

- Primitive Type 決定 Polygon、Polygon Mesh 等表示。
- Radius、Center、Rows／Columns 控制形狀與解析度。

## Demon 專案中的用法

前射來源先用球面設定起點的空間分布，再裁切並 [Scatter](scatter.md)。場景火星也用球體複製檢查粒徑。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Sphere 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-55-16.png)

## 注意事項

解析度及表示類型會影響下游裁切與散點分布，需先選好適合後續操作的幾何類型。
