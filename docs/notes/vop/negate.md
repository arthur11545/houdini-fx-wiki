---
title: Negate
note_id: vop-negate
category: vop
aliases: []
tags:
- Houdini
summary: 對數值逐分量變號。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/negate.html
node_type: vop/negate
---

# Negate

## 運作原理

對數值逐分量變號；向量取負可翻轉方向，長度不變。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

integer、float、vector 或 vector4 數值。

</div>
<div markdown="1">

## Output

取負後的同類型數值。

</div>
</div>

## 常用設定與使用重點

Demon 把向外的 SDF 梯度方向取負，形成朝角色內部的場。
