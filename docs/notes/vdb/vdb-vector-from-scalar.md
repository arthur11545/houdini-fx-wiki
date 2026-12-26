---
title: VDB Vector from Scalar
note_id: vdb-vdb-vector-from-scalar
category: vdb
aliases:
- VDB Vector Merge
tags:
- Houdini
summary: 把三個 scalar VDB 分別當作 X、Y、Z 分量，合成一個 vector VDB。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/vdbvectormerge.html
node_type: sop/vdbvectormerge
---

# VDB Vector from Scalar

## 運作原理

把三個 scalar VDB 分別當作 X、Y、Z 分量，合成一個 vector VDB；不會替你計算梯度。

## 常用設定與使用重點

X／Y／Z Group 對上分量，來源必須有相同解析度與 transform。合併前先確認場名與格線一致。
