---
title: UV Unwrap
note_id: sop-uv-unwrap
category: sop
aliases: []
tags:
- Houdini
summary: 將多邊形投影並整理成不重疊的 UV 區域，為貼圖提供座標。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/uvunwrap.html
node_type: sop/uvunwrap
---

# UV Unwrap

## 運作原理

將多邊形投影並整理成不重疊的 UV 區域，為貼圖提供座標；與 [Primitive Attribute](../vop/primitive-uv.md) 的內在參數座標不同。

## 常用設定與使用重點

檢查投影平面、區域分割與佈局後的拉伸。不能把已展開的貼圖 uv 與曲面本身的 primitive uvw 混為同一資料。
