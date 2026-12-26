---
title: Subtract
note_id: vop-subtract
category: vop
aliases: []
tags:
- Houdini
summary: 從第一個值依序減去後面的值。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/subtract.html
node_type: vop/subtract
---

# Subtract

## 運作原理

從第一個值依序減去後面的值。位置相減可得到相對方向，但順序相反會翻轉方向。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

要相減的相容數值或向量。

</div>
<div markdown="1">

## Output

依序相減後的值，型別由第一個值決定。

</div>
</div>

## 常用設定與使用重點

在相同座標空間做差；P 減中心形成向外偏移，中心減 P 形成向內偏移。
