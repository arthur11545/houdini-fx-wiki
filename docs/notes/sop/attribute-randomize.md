---
title: Attribute Randomize
note_id: sop-attribute-randomize
category: sop
node_type: sop/attribrandomize
aliases: []
tags: [SOP, Demon]
summary: 為點或其他元素產生隨機屬性值。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/attribrandomize.html
---

# Attribute Randomize

為點或其他元素產生隨機屬性值。

## 怎麼用

指定 Attribute Name、層級、分布與 Min／Max；例如以 `pscale` 控制複製物或點的尺寸。

## Demon 專案中的用法

Demon 的圓盤中心點取得不同 `pscale`，讓粒子來源不是相同大小的一圈圓。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

畫面中的 Min／Max 還會受到 Global Scale 影響，不能只看原始隨機範圍。
