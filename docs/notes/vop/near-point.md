---
title: Near Point
note_id: vop-near-point
category: vop
node_type: vop/nearpoint
aliases: []
tags: [VOP, Demon]
summary: 找出參考幾何中離查詢位置最近的點編號。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/vex/functions/nearpoint.html
---

# Near Point

找出參考幾何中離查詢位置最近的點編號。

## 怎麼用

將參考幾何與查詢位置接入；輸出的 point number 可接 Import Point Attribute 的 ptnum。

## Demon 專案中的用法

Demon 對每個粒子找最近的圓盤中心，再讀那個中心的 `P` 與 `pscale`。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

Near Point 輸出的是編號，不是 `P` 或 `pscale`；找的是最近點而非曲面上的最近位置。
