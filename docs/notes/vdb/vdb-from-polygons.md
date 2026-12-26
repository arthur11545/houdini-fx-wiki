---
title: VDB from Polygons
note_id: vdb-from-polygons
category: vdb
node_type: sop/vdbfrompolygons
aliases: []
tags:
- Houdini
- Demon
summary: 由多邊形表面建立距離、密度或表面屬性的 VDB。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/vdbfrompolygons.html
---

# VDB from Polygons

**Context／Operator：** `sop/vdbfrompolygons`

由多邊形表面建立距離、密度或表面屬性的 VDB。

## 運作原理

Distance VDB 記錄到表面的距離，SDF 在內部為負；Fog VDB 記錄填充密度。Surface Attributes 可另把 v 等表面屬性轉為場。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：多邊形表面。
- 2：可選參考 VDB，供複製體素尺寸與方向。

</div>
<div markdown="1">

## Output

- 依開關產生 SDF、Fog 或屬性 VDB。

</div>
</div>

## 使用重點

- Voxel Size 控制體素解析度。
- Fill Interior 讓內部有效範圍延伸。
- Surface Attributes 指定額外要轉出的屬性場。

## Demon 專案中的用法

角色中心線先建立 `surface` SDF；煙霧碰撞分支則從動畫角色建立 `collision` 與速度場 `v`。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 VDB from Polygons 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-06-19.png)

## 注意事項

需要可靠的內外判斷時須檢查表面封閉性。Exterior Band 擴大的是場的覆蓋範圍，不是把碰撞表面向外膨脹。
