---
title: Attribute Noise
note_id: sop-attribute-noise
category: sop
aliases: []
tags:
- Houdini
summary: 在 float 或 vector 屬性上產生連續 Noise，直接改變屬性值，不必另建 VOP 網路。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/attribnoise.html
node_type: sop/attribnoise
---

# Attribute Noise

## 運作原理

在 float 或 vector 屬性上產生連續 Noise，直接改變屬性值，不必另建 VOP 網路。

## 常用設定與使用重點

先選對屬性與型別，再設定 Noise 尺度、振幅和合成方式。修改 P 會改變形狀；修改 density 則影響之後的煙霧來源。
