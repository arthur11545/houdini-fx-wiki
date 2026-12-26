---
title: Volume Slice
note_id: sop-volume-slice
category: sop
aliases: []
tags:
- Houdini
summary: 從三維體積抽出二維切片，用來查看內部數值或建立平面取樣範圍。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/volumeslice.html
node_type: sop/volumeslice
---

# Volume Slice

## 運作原理

從三維體積抽出二維切片，用來查看內部數值或建立平面取樣範圍。

## 常用設定與使用重點

Source Group 選場；Method 決定切片形式。調整切片方向與位置後，在切片範圍散點並用 [Volume Trail](volume-trail.md) 檢查流向。
