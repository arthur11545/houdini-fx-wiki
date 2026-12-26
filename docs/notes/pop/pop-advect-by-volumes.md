---
title: POP Advect by Volumes
note_id: pop-pop-advect-by-volumes
category: pop
node_type: dop/popadvectbyvolumes
aliases: []
tags:
- Houdini
- Demon
summary: 取樣體積速度場，用來帶動 POP 粒子。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/dop/popadvectbyvolumes.html
---

# POP Advect by Volumes

**Context／Operator：** `dop/popadvectbyvolumes`

取樣體積速度場，用來帶動 POP 粒子。

## 運作原理

在粒子位置讀取向量場，再依 Advection Type 更新力、速度或位置。Velocity Blend 控制速度更新的混合程度。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- POP／DOP 流程接線。
- Velocity Source 參數指定 SOP、DOP 或 context geometry 的場來源。

</div>
<div markdown="1">

## Output

- 供求解器使用的粒子更新資料；具體改變取決於 Advection Type。

</div>
</div>

## 使用重點

- SOP 與 Field Name 選取真正的向量場。
- Velocity Scale 控制場強度；Advection Type 決定更新方式。

## Demon 專案中的用法

先讀取煙霧 vel，再讀密度梯度向量場，讓第二批粒子受到煙霧流動與聚集方向影響。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 POP Advect by Volumes 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-38-05.png)

## 注意事項

名稱叫 density 的 scalar 密度不能直接當速度使用；此專案第二路先由 [Volume Analysis](../sop/volume-analysis.md) 計算成梯度向量場。
