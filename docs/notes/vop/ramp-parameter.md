---
title: Ramp Parameter
note_id: vop-ramp-parameter
category: vop
aliases:
- Ramp
tags:
- Houdini
summary: 以輸入位置查詢可編輯曲線，取得該位置的數值或顏色。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/rampparm.html
node_type: vop/rampparm
---

# Ramp Parameter

## 運作原理

以輸入位置查詢可編輯曲線，取得該位置的數值或顏色；父層參數介面才是實際調整曲線的地方。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

查詢曲線的位置，通常先映射到 0–1。

</div>
<div markdown="1">

## Output

曲線對應的 float 或 color。

</div>
</div>

## 常用設定與使用重點

選 Float 或 Color，設定獨立的參數名稱。把 nage 或 curveu 等進度映射成尺寸、振幅或時間節奏。
