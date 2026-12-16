---
title: Attribute Blur
note_id: sop-attribute-blur
category: sop
node_type: sop/attribblur
aliases: []
tags: [SOP, Demon]
summary: 以鄰近點平滑指定屬性。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/attribblur.html
---

# Attribute Blur

以鄰近點平滑指定屬性。

## 怎麼用

在 Attributes 填 `P` 可平滑點位置；Iterations 與 Step Size 控制平滑累積程度。

## Demon 專案中的用法

Demon 以 80 次迭代、0.5 Step Size 模糊粒子位置，再與原位置按年齡混合。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

直接模糊 `P` 會改變輪廓；需要保留局部細節時，可像本專案一樣再與原位置混合。
