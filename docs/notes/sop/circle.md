---
title: Circle
note_id: sop-circle
category: sop
aliases: []
tags:
- Houdini
summary: 建立圓、橢圓或圓弧，依幾何類型與閉合設定可作為曲線或面狀來源。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/circle.html
node_type: sop/circle
---

# Circle

## 運作原理

建立圓、橢圓或圓弧，依幾何類型與閉合設定可作為曲線或面狀來源。

## 常用設定與使用重點

先確認 Primitive Type、方向與半徑，再檢查是否形成可散點的面。Demon 用圓形分布作為引導線起點與粒子發射截面。
