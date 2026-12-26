---
title: Line
note_id: sop-line
category: sop
node_type: sop/line
aliases: []
tags:
- Houdini
- Demon
summary: 依起點、方向和長度建立直線或一列點。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/line.html
---

# Line

**Context／Operator：** `sop/line`

依起點、方向和長度建立直線或一列點。

## 運作原理

先設定空間方向，再以 Points 指定沿線的取樣點數；Primitive Type 決定是否建立曲線連接。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 由節點參數產生，不需輸入幾何。

</div>
<div markdown="1">

## Output

- 直線曲線或沿線點列。

</div>
</div>

## 使用重點

- Origin、Direction、Length 定義直線。
- Points 控制點數；後續也可用 [Resample](resample.md) 重取樣。

## Demon 專案中的用法

沿局部 Z 軸建立基礎直線，再用 [Copy to Points](copy-to-points.md) 複製到帶有 N 的起點，形成前方展開的引導線。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Line 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-44.png)

## 注意事項

基礎線的軸向需要配合複製節點使用的方向屬性，否則複製後可能偏轉。
