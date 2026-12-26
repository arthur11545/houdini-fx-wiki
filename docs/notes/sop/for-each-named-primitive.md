---
title: For-Each Named Primitive
note_id: sop-for-each-named-primitive
category: sop
aliases: []
tags:
- Houdini
summary: 依名稱屬性把幾何分件，每輪處理一件，再收集結果。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/block_begin.html
- https://www.sidefx.com/docs/houdini/nodes/sop/block_end.html
---

# For-Each Named Primitive

## 運作原理

依名稱屬性把幾何分件，每輪處理一件，再收集結果。這是由 Block Begin 與 Block End 組成的 SOP 迴圈工作流程。

## 常用設定與使用重點

使用可辨識各件的屬性，例如 name 或 class；核對迭代方式、Piece Attribute 與收集方式。不要把次數迴圈與逐件迴圈混用。
