---
title: Bend
note_id: sop-bend
category: sop
node_type: sop/bend
aliases: []
tags: [SOP, Demon]
summary: 在捕捉區域內對幾何做彎曲、扭轉或收縮。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/bend.html
---

# Bend

在捕捉區域內對幾何做彎曲、扭轉或收縮。

## 怎麼用

開啟 Twist，設定捕捉方向與長度；需要每條線不同強度時，可用 Twist Attribute 縮放角度。

## Demon 專案中的用法

Demon 將基礎 Twist 設為 360 度，以 `twist` 屬性調整各條線，形成螺旋狀引導曲線。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

捕捉範圍或軸向不對時，曲線會繞錯位置；先顯示捕捉區域再調角度。
