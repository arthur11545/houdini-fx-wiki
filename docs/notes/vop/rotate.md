---
title: Rotate
note_id: vop-rotate
category: vop
aliases: []
tags:
- Houdini
summary: 對 matrix3 或 matrix 套用指定軸與角度的旋轉。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/rotate.html
node_type: vop/rotate
---

# Rotate

## 運作原理

對 matrix3 或 matrix 套用指定軸與角度的旋轉；輸出是矩陣，不是旋轉後的位置。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

矩陣、angle 弧度角，以及單位向量 axis。

</div>
<div markdown="1">

## Output

套用旋轉後的矩陣。

</div>
</div>

## 常用設定與使用重點

angle 使用弧度，axis 必須正規化。繞曲線旋轉時，先減去曲線位置、套用旋轉矩陣，再加回中心。
