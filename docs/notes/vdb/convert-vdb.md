---
title: Convert VDB
note_id: vdb-convert-vdb
category: vdb
node_type: sop/convertvdb
aliases: []
tags:
- Houdini
- Demon
summary: 在 VDB、Houdini Volume 與多邊形之間轉換資料。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/convertvdb.html
---

# Convert VDB

**Context／Operator：** `sop/convertvdb`

在 VDB、Houdini Volume 與多邊形之間轉換資料。

## 運作原理

Convert To 決定幾何表示；VDB Class、VDB Type 與 Precision 則控制場的語意、體素值型別及精度。

依 Convert To 轉成 VDB、Volume、Polygons 或 Polygon Soup；多邊形轉換也可指定參考表面與遮罩。

## 使用重點

- VDB Type 可在 scalar 和 vector 型別間轉換。
- Isovalue 控制體積表面轉多邊形時的位置。

## Demon 專案中的用法

先轉為 Vector Float，準備承接後面 VOP 計算的方向場。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Convert VDB 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-08.png)

## 注意事項

Scalar 轉 vector 只是把值複製到各分量；它不會自動計算梯度或速度方向。
