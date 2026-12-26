---
title: Blast
note_id: sop-blast
category: sop
aliases: []
tags:
- Houdini
summary: 依群組或選取條件移除幾何元素。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/blast.html
node_type: sop/blast
---

# Blast

## 運作原理

依群組或選取條件移除幾何元素；反選可只留下指定區域。它處理元素本身，與刪除屬性不同。

## 常用設定與使用重點

Group 指定選取範圍；Group Type 要對上點或面等層級。Delete Non Selected 改成只保留選取部分。Demon 用它保留四肢的發射區。
