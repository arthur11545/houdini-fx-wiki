---
title: Find Attribute Value by Index
note_id: vop-find-attribute-value-by-index
category: vop
aliases: []
tags:
- Houdini
summary: 在同一搜尋條件的多筆匹配結果中，依 Index 取回指定一筆的元素編號。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/findattribvalindex.html
node_type: vop/findattribvalindex
---

# Find Attribute Value by Index

## 運作原理

在同一搜尋條件的多筆匹配結果中，依 Index 取回指定一筆的元素編號。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

來源、屬性條件與匹配結果中的 Index。

</div>
<div markdown="1">

## Output

元素編號；找不到時為 -1。

</div>
</div>

## 常用設定與使用重點

先以 [Find Attribute Value Count](find-attribute-value-count.md) 取得筆數，Index 從零開始；查不到時回傳 -1，不可直接當成有效編號。
