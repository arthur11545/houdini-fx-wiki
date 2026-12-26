---
title: Grid
note_id: sop-grid
category: sop
aliases: []
tags:
- Houdini
summary: 建立平面幾何，可作為建模、散點或最近表面查詢的簡單目標。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/grid.html
node_type: sop/grid
---

# Grid

## 運作原理

建立平面幾何，可作為建模、散點或最近表面查詢的簡單目標。

## 常用設定與使用重點

Orientation 與 Size 決定平面方向和範圍；Rows／Columns 控制細分。測試 [XYZ Distance](../vop/xyz-distance.md) 時，先用這種簡單表面檢查查詢位置與結果。
