---
title: Volume Analysis
note_id: sop-volume-analysis
category: sop
node_type: sop/volumeanalysis
aliases: []
tags:
- Houdini
- Demon
summary: 分析 Houdini Volume 的梯度、曲率等空間變化。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/volumeanalysis.html
---

# Volume Analysis

**Context／Operator：** `sop/volumeanalysis`

分析 Houdini Volume 的梯度、曲率等空間變化。

## 運作原理

利用相鄰體素計算導數。Gradient 的方向指向數值增加最快處，長度反映變化有多陡。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：標準 Houdini Volume；以 Source Group 選擇要分析的場。

</div>
<div markdown="1">

## Output

- 分析後的 scalar 或 vector volumes，依操作而定；需要新建向量分量時使用 .x、.y、.z 名稱。

</div>
</div>

## 使用重點

- Source Group 指定來源體積。
- Analysis 選擇 Gradient 等分析方式。

## Demon 專案中的用法

對快取煙霧的 `density` 計算梯度，再把這個向量場交給另一批粒子作聚集方向。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Volume Analysis 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-09-35.png)

## 注意事項

官方文件明確說此節點不處理 VDB。來源是 VDB 時須先確認轉換流程；Demon 此段 Pyro 輸出使用 Houdini Volume。
