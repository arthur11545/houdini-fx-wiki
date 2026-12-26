---
title: Merge（SOP）
note_id: sop-merge
category: sop
aliases:
- Merge
tags:
- Houdini
summary: 將多路幾何匯入同一條資料流，不會自動把相鄰的點焊接，也不會把數個體積的值相加。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/merge.html
node_type: sop/merge
---

# Merge（SOP）

## 運作原理

將多路幾何匯入同一條資料流，不會自動把相鄰的點焊接，也不會把數個體積的值相加。

## 常用設定與使用重點

合併前保留各分支需要的屬性與場名。Demon 將 density 與 v 兩路體積放到同一資料流，再交給 [Pyro Solver](../pyro/pyro-solver.md)。
