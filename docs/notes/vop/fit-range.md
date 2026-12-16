---
title: Fit Range
note_id: vop-fit-range
category: vop
node_type: vop/fit
aliases: []
tags: [VOP, Demon]
summary: 把來源範圍的值線性重映射到目標範圍。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/fit.html
---

# Fit Range

把來源範圍的值線性重映射到目標範圍。

## 怎麼用

將值接到 val，設定 Source Min／Max 與 Destination Min／Max；把目標範圍設為 1 到 0 可反轉明暗。

## Demon 專案中的用法

Demon 以距離作 val，將圓盤中心映為較高遮罩、外圍映為較低遮罩；其他 Fit 也用於隨機值與年齡控制。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

Fit Range 會夾住超出來源範圍的值；由接線輸入的端點會覆蓋面板上的靜態參數。
