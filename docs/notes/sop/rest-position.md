---
title: Rest Position
note_id: sop-rest-position
category: sop
node_type: sop/rest
aliases:
- Rest
- rest1
tags:
- Houdini
- Demon
summary: 保存幾何的參考位置，讓 Noise 等運算能在原始空間取樣。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/rest.html
---

# Rest Position

**Context／Operator：** `sop/rest`

保存幾何的參考位置，讓 Noise 等運算能在原始空間取樣。

## 運作原理

Store Rest 將當下位置存進 `rest`；後續即使 `P` 隨動畫或模擬改變，仍能用保存的座標取樣程序紋理。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要寫入 rest 的幾何。
- 2：可選的參考幾何；使用時須與第一輸入拓樸對應。

</div>
<div markdown="1">

## Output

- 帶有參考位置屬性的幾何；預設 Point vector 屬性為 `rest`。

</div>
</div>

## 使用重點

- Mode 控制保存、取回或交換參考狀態。
- Rest Attribute Name 指定參考位置屬性名稱。

## Demon 專案中的用法

粒子來源先保存 `rest`，後面以這個固定座標取樣 Noise，避免紋理因粒子位移而滑動。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Rest Position 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-02-32.png)

## 注意事項

放置位置決定保存哪個空間；若每幀重新覆寫 rest，便無法維持同一組參考座標。
