---
title: Get Attribute
note_id: vop-get-attribute
category: vop
aliases: []
tags:
- Houdini
summary: 依元素編號與屬性層級，讀取指定幾何上的屬性值。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/getattrib.html
node_type: vop/getattrib
---

# Get Attribute

## 運作原理

依元素編號與屬性層級，讀取指定幾何上的屬性值；它不會替你搜尋最近點。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

來源幾何、屬性名稱、層級及元素編號；頂點資料另需正確索引。

</div>
<div markdown="1">

## Output

所選型別的屬性值；使用前檢查索引有效性。

</div>
</div>

## 常用設定與使用重點

Signature、Attribute Class 和屬性名稱需對上資料。先用 [Find Attribute Value](find-attribute-value.md) 找編號，再讀 P 或其他屬性。
