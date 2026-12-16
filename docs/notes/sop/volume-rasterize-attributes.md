---
title: Volume Rasterize Attributes
note_id: sop-volume-rasterize-attributes
category: sop
node_type: sop/volumerasterizeattributes
aliases: []
tags: [SOP, Demon]
summary: 把點上的 float 或 vector 屬性取樣成 VDB。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumerasterizeattributes.html
---

# Volume Rasterize Attributes

把點上的 float 或 vector 屬性取樣成 VDB。

## 怎麼用

輸入帶有目標屬性的點，將 Attributes 設為 `density`；Voxel Size、Particle Scale 會影響體積細節與厚度。

## Demon 專案中的用法

Demon 先把 `Cd.x` 寫成點屬性 `density`，再用此節點形成煙霧體積。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

若輸入點缺少指定的屬性，輸出不會得到預期的密度；先用 Geometry Spreadsheet 檢查。
