---
title: Anti-Aliased Flow Noise
note_id: vop-anti-aliased-flow-noise
category: vop
node_type: vop/aaflownoise
aliases: []
tags: [VOP, Demon]
summary: 產生可用 Flow 參數控制的平滑雜訊。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/aaflownoise.html
---

# Anti-Aliased Flow Noise

產生可用 Flow 參數控制的平滑雜訊。

## 怎麼用

至少連接 pos；調整 Frequency、Amplitude、Flow 等參數，再將 noise 接到遮罩或位移運算。

## Demon 專案中的用法

Demon 用它打破煙團的距離遮罩，也以 `id_orig` 偏移每組拖尾的 Noise 取樣位置。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

offset 是 Noise 取樣偏移，並不會自動把幾何座標重設到每組自己的中心。
