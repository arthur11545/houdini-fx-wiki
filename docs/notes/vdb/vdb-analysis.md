---
title: VDB Analysis
note_id: vdb-vdb-analysis
category: vdb
aliases: []
tags:
- Houdini
summary: 對 VDB 計算梯度、曲率或其他分析場，產生新的 VDB 數值。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/vdbanalysis.html
node_type: sop/vdbanalysis
---

# VDB Analysis

## 運作原理

對 VDB 計算梯度、曲率或其他分析場，產生新的 VDB 數值。與處理標準體積的 [Volume Analysis](../sop/volume-analysis.md) 分開使用。

## 常用設定與使用重點

Group 選要分析的場，Operator 選分析方式，Output Name 決定結果命名。表面約束可由 SDF 計算 Closest Point 場。
