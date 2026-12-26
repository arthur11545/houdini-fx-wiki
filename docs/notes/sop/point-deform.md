---
title: Point Deform
note_id: sop-point-deform
category: sop
node_type: sop/pointdeform
aliases: []
tags:
- Houdini
- Demon
summary: 把參考點網格的變形傳給另一份幾何。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/pointdeform.html
---

# Point Deform

**Context／Operator：** `sop/pointdeform`

把參考點網格的變形傳給另一份幾何。

## 運作原理

比較靜止與變形後的控制點，計算局部變換，再依捕捉權重帶動第一輸入的點。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要被帶動的幾何，例如在靜止角色上建立的粒子。
- 2：靜止控制網格。
- 3：變形後控制網格，須與第二輸入保持點及連接關係對應。

</div>
<div markdown="1">

## Output

- 隨控制網格變形後的第一輸入幾何。

</div>
</div>

## 使用重點

- Mode 選擇 Capture、Deform 或兩者一起執行。
- Radius、最少及最多捕捉點數控制局部影響範圍。

## Demon 專案中的用法

先在靜止角色周圍完成粒子形狀，再以 `geo_rest` 和 `geo_anim` 把粒子帶回角色動畫。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Point Deform 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-35-17.png)

## 注意事項

第二、三輸入要維持對應；第一輸入可以是不同拓樸的粒子。半徑太大可能讓身體另一側也影響粒子。
