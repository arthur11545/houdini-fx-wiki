---
title: Copy to Points
note_id: sop-copy-to-points
category: sop
node_type: sop/copytopoints
aliases: []
tags: [SOP, Demon]
summary: 把第一輸入的幾何複製到第二輸入的每個點。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/copytopoints-.html
---

# Copy to Points

把第一輸入的幾何複製到第二輸入的每個點。

## 怎麼用

第一輸入接要複製的線或圓，第二輸入接目標點；目標點上的 `pscale` 等屬性可控制每份複本。

## Demon 專案中的用法

Demon 分別把線段複製到環形起點，以及把圓盤複製到煙團中心點。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

輸入順序會決定「複製什麼」和「複製到哪裡」；大批實體複本會增加幾何量。
