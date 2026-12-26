---
title: Points from Volume
note_id: sop-points-from-volume
category: sop
aliases: []
tags:
- Houdini
summary: 在封閉幾何或體積範圍內建立規則分布的點，適合為速度場提供取樣起點。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/pointsfromvolume.html
node_type: sop/pointsfromvolume
---

# Points from Volume

## 運作原理

在封閉幾何或體積範圍內建立規則分布的點，適合為速度場提供取樣起點。

## 常用設定與使用重點

Source Type 區分幾何、Fog 與 SDF；Point Separation 決定點距。Demon 將這些點交給 [Volume Trail](volume-trail.md) 檢查場線。
