---
title: Attribute Promote
note_id: sop-attribute-promote
category: sop
node_type: sop/attribpromote
aliases: []
tags: [SOP, Demon]
summary: 把屬性從 Point、Primitive 等層級提升或降級。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/attribpromote.html
---

# Attribute Promote

把屬性從 Point、Primitive 等層級提升或降級。

## 怎麼用

選 Original Name／Class、New Class 和合併方法；Point 到 Detail 時，Maximum 可取得全體點中的最大值。

## Demon 專案中的用法

Demon 將 Point `age` 的最大值存為 Detail `age_max`，供後面的年齡混合運算使用。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

不要把 Detail 的單一值誤認成每點各自的值；重新命名後也要核對下游讀取的名稱。
