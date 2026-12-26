---
title: POP Wind
note_id: pop-pop-wind
category: pop
node_type: dop/popwind
aliases: []
tags:
- Houdini
- Demon
summary: 以環境風速與空氣阻力帶動粒子。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/dop/popwind.html
---

# POP Wind

**Context／Operator：** `dop/popwind`

以環境風速與空氣阻力帶動粒子。

## 運作原理

寫入 targetv 與 airresist，讓粒子速度受風場牽引；Noise 可增加局部變化。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- POP／DOP 流程接線；可由上游粒子 stream 限定作用範圍。

</div>
<div markdown="1">

## Output

- 接回求解流程的風場資料；更新 targetv、airresist。

</div>
</div>

## 使用重點

- Wind Velocity 決定主風向，Wind Speed 控制倍率。
- Air Resistance 決定跟隨風場的程度。
- Noise 與 VEXpressions 可加入每顆粒子的差異。

## Demon 專案中的用法

場景火星沿向上且略帶側向的風飄動，並以 id 錯開 Noise 和風速倍率。

[查看製作流程](../project-log/demon/environment-sparks.md)。

![Demon 專案中 POP Wind 的節點或設定畫面](../../assets/images/demon-environment-sparks/Snipaste_2026-12-25_23-34-31.png)

## 注意事項

風速與空氣阻力需要一起理解；單看主風向不足以決定粒子的最終運動。
