---
title: Group
note_id: sop-group
category: sop
aliases:
- Group Create
tags:
- Houdini
summary: 把符合條件的元素標記為群組，供後續節點選取。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/groupcreate.html
node_type: sop/groupcreate
---

# Group

## 運作原理

把符合條件的元素標記為群組，供後續節點選取；建立群組不會自動刪除其他元素。

## 常用設定與使用重點

Group Name 與 Group Type 決定名稱、層級；可依 Base Group 或空間範圍選取。Demon 先選四肢區域，再以 [Blast](blast.md) 留下來源。
