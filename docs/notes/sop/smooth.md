---
title: Smooth
note_id: sop-smooth
category: sop
aliases: []
tags:
- Houdini
summary: 重新調整既有點或浮點屬性，減少局部不連續，不會靠增加點數取得平滑。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/smooth.html
node_type: sop/smooth
---

# Smooth

## 運作原理

重新調整既有點或浮點屬性，減少局部不連續，不會靠增加點數取得平滑。

## 常用設定與使用重點

Attributes 可選 P；平滑強度與迭代控制修整程度。Constrained Boundary 可限制邊界移動。Demon 用它整理內移後的引導曲線。
