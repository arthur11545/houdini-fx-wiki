---
title: Trail
note_id: sop-trail
category: sop
node_type: sop/trail
aliases: []
tags:
- Houdini
- Demon
summary: 讀取不同時間的點位置，建立拖尾或計算速度。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/trail.html
---

# Trail

**Context／Operator：** `sop/trail`

讀取不同時間的點位置，建立拖尾或計算速度。

## 運作原理

Compute Velocity 由相鄰時間的位置差估算 Point vector 屬性 `v`，並換算為每秒速度；拖尾模式則輸出跨幀的幾何軌跡。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：可在不同時間求值的幾何；點數或順序變動時需要穩定的識別屬性。

</div>
<div markdown="1">

## Output

- 依 Result Type 輸出拖尾幾何，或帶有 `v` 的幾何。

</div>
</div>

## 使用重點

- Result Type 決定建立拖尾或計算速度。
- Match by Attribute 可用 `id` 對應各幀同一粒子。
- Velocity Approximation 控制使用前、後或中央差分。

## Demon 專案中的用法

角色環繞粒子以 `id` 對應後計算速度；前射流程也用速度判斷發射點是否已停止。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Trail 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-35-17.png)

## 注意事項

Trail 比較跨幀位置；[Volume Trail](volume-trail.md) 則沿空間速度場畫流線，兩者用途不同。
