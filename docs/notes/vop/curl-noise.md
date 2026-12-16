---
title: Curl Noise
note_id: vop-curl-noise
category: vop
node_type: vop/curlnoise
aliases: []
tags: [VOP, Demon]
summary: 產生具有旋流感的向量 Noise。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/curlnoise.html
---

# Curl Noise

產生具有旋流感的向量 Noise。

## 怎麼用

把位置接到 pos，調整 Frequency、Amplitude 等控制細節與強度；需要位移時再加回 `P`。

## Demon 專案中的用法

Demon 用它打散引導曲線，也在 POP 的移動 VOP 中增加粒子流動變化。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

Noise 輸出必須接到實際位移或力的路徑，才會改變幾何；過高強度可能遮蓋原引導形狀。
