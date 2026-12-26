---
title: Add（VOP）
note_id: vop-add
category: vop
aliases: []
tags:
- Houdini
summary: 將輸入的值相加。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/add.html
node_type: vop/add
---

# Add（VOP）

## 運作原理

將輸入的值相加；位置加位移會得到新位置，與 SOP 建點的 Add 不同。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

多個相容的數值、向量或矩陣。

</div>
<div markdown="1">

## Output

Combined Value：所有輸入之和。

</div>
</div>

## 常用設定與使用重點

檢查第一個值與後續數值的型別。Demon 用它把 Noise 位移加回 P。
