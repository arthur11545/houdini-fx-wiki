---
title: Add（SOP）
note_id: sop-add
category: sop
node_type: sop/add
aliases: []
tags:
- Houdini
- Demon
summary: 建立參考點，或把指定點連成多邊形與曲線。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/add.html
---

# Add（SOP）

**Context／Operator：** `sop/add`

建立參考點，或把指定點連成多邊形與曲線。

## 運作原理

沒有輸入時直接建立幾何；有輸入時可追加點、重建連線，或保留點而移除原本連線。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：可選的既有幾何；建立獨立參考點時可不接輸入。

</div>
<div markdown="1">

## Output

- 新增或重新連接後的點與多邊形。

</div>
</div>

## 使用重點

- Points 設定新增點的位置。
- Polygons 控制按編號或群組連點的方式。

## Demon 專案中的用法

在角色中心放置單點，讓來源點可計算到中心的距離；前射分支則用後方參考點建立方向。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Add（SOP） 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-24-46.png)

## 注意事項

這是建立幾何的 SOP；VOP 內的 Add 只把數值相加。
