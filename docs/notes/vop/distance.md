---
title: Distance
note_id: vop-distance
category: vop
aliases: []
tags:
- Houdini
summary: 計算兩個三維或四維位置之間的距離，結果是純量，不是位移方向。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/distance.html
node_type: vop/distance
---

# Distance

## 運作原理

計算兩個三維或四維位置之間的距離，結果是純量，不是位移方向。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

兩個同維度的位置向量。

</div>
<div markdown="1">

## Output

兩位置的距離，float。

</div>
</div>

## 常用設定與使用重點

兩個位置必須使用相同座標空間；搭配 [Fit Range](fit-range.md) 可將距離轉成遮罩或混合比例。
