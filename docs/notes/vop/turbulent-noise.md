---
title: Turbulent Noise
note_id: vop-turbulent-noise
category: vop
aliases:
- Turbulence Noise
tags:
- Houdini
summary: 將多層不同頻率的 Noise 疊加成較複雜的不規則訊號。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/turbnoise.html
node_type: vop/turbnoise
---

# Turbulent Noise

## 運作原理

將多層不同頻率的 Noise 疊加成較複雜的不規則訊號；它是取樣函式，不會自動執行流體模擬。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

取樣位置與選用的 Noise 控制值。

</div>
<div markdown="1">

## Output

依 Signature 產生純量或向量 Noise。

</div>
</div>

## 常用設定與使用重點

Frequency 控制尺度，Amplitude 控制幅度；依 Signature 選純量或向量。Demon 用 rest 取樣，讓 Noise 圖案固定在來源位置。
