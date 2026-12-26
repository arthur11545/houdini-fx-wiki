---
title: Find Attribute Value Count
note_id: vop-find-attribute-value-count
category: vop
aliases: []
tags:
- Houdini
summary: 計算整數或字串屬性符合搜尋值的元素數量，方便處理多筆相同 ID 的資料。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 21.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/findattribvalcount.html
node_type: vop/findattribvalcount
---

# Find Attribute Value Count

## 運作原理

計算整數或字串屬性符合搜尋值的元素數量，方便處理多筆相同 ID 的資料。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

來源幾何、屬性層級、名稱與搜尋值。

</div>
<div markdown="1">

## Output

符合條件的元素數量，integer。

</div>
</div>

## 常用設定與使用重點

來源、屬性層級及搜尋型別要一致；不是以 float 做近似比對。
