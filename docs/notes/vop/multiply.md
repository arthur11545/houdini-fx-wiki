---
title: Multiply
note_id: vop-multiply
category: vop
aliases: []
tags:
- Houdini
summary: 計算輸入的乘積。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/multiply.html
node_type: vop/multiply
---

# Multiply

## 運作原理

計算輸入的乘積；float 乘 vector 可縮放位移，vector 乘 vector 是分量運算，矩陣乘法則需要注意順序。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

相容的數值、向量或矩陣。

</div>
<div markdown="1">

## Output

Combined Value：乘積。

</div>
</div>

## 常用設定與使用重點

以遮罩乘位移可控制效果範圍；縮放軸向分量可壓低垂直擾動。
