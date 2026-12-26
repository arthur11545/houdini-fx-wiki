---
title: Cellular Noise
note_id: vop-cellular-noise
category: vop
aliases:
- Anti-Aliased Cellular Noise
tags:
- Houdini
summary: 產生二維、具抗鋸齒處理的細胞狀圖案。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/cellnoise.html
node_type: vop/cellnoise
---

# Cellular Noise

## 運作原理

產生二維、具抗鋸齒處理的細胞狀圖案；適合材質取樣，與 [Worley Noise](worley-noise.md) 的原始距離輸出不同。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

二維 s、t 取樣座標與圖案控制值。

</div>
<div markdown="1">

## Output

細胞圖案的距離訊號，可作為遮罩或混合權重。

</div>
</div>

## 常用設定與使用重點

以 s、t 指定二維取樣座標；確認外層 context 使用的預設座標。它不是三維 [Worley Noise](worley-noise.md) 所有用途的直接替代。
