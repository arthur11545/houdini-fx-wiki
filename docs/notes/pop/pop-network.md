---
title: POP Network
note_id: pop-pop-network
category: pop
aliases: []
tags:
- Houdini
summary: 在幾何流程中建立並執行粒子動力學網路，讓來源、速度與受力等資料由求解器隨時間更新。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/dopnet.html
- https://www.sidefx.com/docs/houdini/nodes/dop/popsource.html
---

# POP Network

## 運作原理

在幾何流程中建立並執行粒子動力學網路，讓來源、速度與受力等資料由求解器隨時間更新。

## 常用設定與使用重點

內部以 [POP Source](pop-source.md) 發射，串接 [POP Wind](pop-wind.md) 或 [POP Advect by Volumes](pop-advect-by-volumes.md) 等操作。修改來源或模擬條件後重置並重算；不同來源的 id 要維持可辨識。
