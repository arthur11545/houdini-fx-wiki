---
title: Minimum Position
note_id: vop-minimum-position
category: vop
aliases:
- Minpos
tags:
- Houdini
summary: 從查詢位置尋找目標幾何表面最近的位置。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/minpos.html
node_type: vop/minpos
---

# Minimum Position

## 運作原理

從查詢位置尋找目標幾何表面最近的位置；結果可落在面內，不一定是現有頂點。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

Input Geometry 與 Position；可限制搜尋距離。

</div>
<div markdown="1">

## Output

Closest Position：目標表面的最近位置。

</div>
</div>

## 常用設定與使用重點

確認來源幾何與查詢位置在相同空間。Demon 將結果與粒子位置交給 [Distance](distance.md)，再以 [Mix](mix.md) 控制回拉。
