---
title: Find Shortest Path
note_id: sop-find-shortest-path
category: sop
node_type: sop/findshortestpath
aliases: []
tags:
- Houdini
- Demon
summary: 沿幾何連接邊尋找起點到終點的最低成本路徑。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/findshortestpath.html
---

# Find Shortest Path

**Context／Operator：** `sop/findshortestpath`

沿幾何連接邊尋找起點到終點的最低成本路徑。

## 運作原理

把連接邊視為可走的網路，依路徑成本選擇路線；開啟 Output Paths 時輸出 polygon curves。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：提供可行走連接邊的表面幾何。
- 2：可選起終點參考幾何；接入後 Start／End Points 指向此輸入的點。

</div>
<div markdown="1">

## Output

- 找到的路徑曲線，以及依設定保留的來源幾何和路徑屬性。

</div>
</div>

## 使用重點

- Start Points、End Points 指定起終點。
- Output Paths 控制一對、多對或每個終點的路徑輸出。
- Path Costs 可讓路徑考慮長度以外的代價。

## Demon 專案中的用法

從背部附近的起點沿角色網格，尋找通往四肢的路徑，作為貼身粒子引導線。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Find Shortest Path 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-46-31.png)

## 注意事項

路徑受網格連接限制；不相連區域之間不會憑空產生跨越空間的連線。
