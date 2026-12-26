---
title: Transform
note_id: sop-transform
category: sop
node_type: sop/xform
aliases: []
tags:
- Houdini
- Demon
summary: 在 SOP 中平移、旋轉或縮放幾何。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/xform.html
---

# Transform

**Context／Operator：** `sop/xform`

在 SOP 中平移、旋轉或縮放幾何。

## 運作原理

依變換順序及 Pivot 建立矩陣，作用在選取幾何上；帶有對應 transform type 的屬性也可能一起轉換。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要變換的幾何。

</div>
<div markdown="1">

## Output

- 變換後的幾何及受影響的屬性。

</div>
</div>

## 使用重點

- Translate、Rotate、Scale 與 Uniform Scale 控制整體變換。
- Pivot Transform 決定旋轉與縮放中心。

## Demon 專案中的用法

製作時先放大角色，讓粒子和煙霧細節較容易調整；輸出前再恢復作品使用的比例。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Transform 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-05.png)

## 注意事項

這裡介紹 SOP 的幾何變換。物件層級、USD Xform 與 SOP 各自的座標空間需要分清楚。
