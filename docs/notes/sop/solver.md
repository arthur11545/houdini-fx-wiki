---
title: Solver（SOP）
note_id: sop-solver
category: sop
aliases:
- Solver SOP
tags:
- Houdini
summary: 把上一幀結果回饋到目前影格的 SOP 計算，讓位移或屬性變化跨幀累積。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/solver.html
node_type: sop/solver
---

# Solver（SOP）

## 運作原理

把上一幀結果回饋到目前影格的 SOP 計算，讓位移或屬性變化跨幀累積。

## 常用設定與使用重點

內部 prev_frame 與目前來源是不同資料；先確認回饋接線。修改初始條件後需重置模擬。可搭配 [VDB Advect Points](../vdb/vdb-advect-points.md) 累積平流。
