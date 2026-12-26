---
title: Pyro Solver（SOP）
note_id: pyro-solver-sop
category: pyro
node_type: sop/pyrosolver
aliases:
- Pyro Solver
tags:
- Houdini
- Demon
summary: 在 SOP 介面中以來源與碰撞場進行 Pyro 模擬。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/pyrosolver.html
---

# Pyro Solver（SOP）

**Context／Operator：** `sop/pyrosolver`

在 SOP 介面中以來源與碰撞場進行 Pyro 模擬。

## 運作原理

封裝內部 DOP 求解網路。Sourcing 將來源體積對應到 density、vel、divergence 等模擬欄位，結果隨時間演化。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：用於 sourcing 的具名 Volume／VDB。
- 2：碰撞幾何或 SDF 及運動資料，依 Collision 設定使用。

</div>
<div markdown="1">

## Output

- Output 頁面勾選的模擬欄位；可依設定轉成 VDB。

</div>
</div>

## 使用重點

- Sourcing 分開指定 Source Volume、Target Field、Operation。
- Fields／Shape 控制消散、擾動等行為。
- Output 決定儲存哪些欄位。

## Demon 專案中的用法

前射煙霧把 density 加到煙量與膨脹，v 加到 vel，再由局部擾動形成翻捲；角色環繞煙霧另接入動畫碰撞。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Pyro Solver（SOP） 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-27_01-49-25.png)

## 注意事項

來源名稱不必等於模擬欄位名稱，例如 v → vel；修改來源或求解設定後須重算。這篇介紹 SOP 包裝節點。
