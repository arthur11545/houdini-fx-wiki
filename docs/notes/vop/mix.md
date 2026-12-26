---
title: Mix
note_id: vop-mix
category: vop
aliases: []
tags:
- Houdini
summary: 依 bias 在兩個值之間做線性插值。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/mix.html
node_type: vop/mix
---

# Mix

## 運作原理

依 bias 在兩個值之間做線性插值；bias 為零取第一個值，為一取第二個值。超出範圍時會外插。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

input1、input2：兩個同類型值；bias：混合權重。

</div>
<div markdown="1">

## Output

blend：混合後的值。

</div>
</div>

## 常用設定與使用重點

混合兩個位置就能控制回拉或變形量；不想外插時先限制 bias。
