---
title: Merge（LOP）
note_id: solaris-usd-merge
category: solaris-usd
aliases:
- Merge
tags:
- Houdini
summary: 將多路 USD 圖層堆疊組成同一個 Stage，輸入順序會影響意見強度。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/merge.html
node_type: lop/merge
---

# Merge（LOP）

## 運作原理

將多路 USD 圖層堆疊組成同一個 Stage，輸入順序會影響意見強度；這不是 SOP 幾何合併。

## 常用設定與使用重點

檢查 Merge Style、重複 prim 路徑與圖層順序。Demon 在這裡組合場景、煙霧及粒子，再設定 [Light Linker](light-linker.md) 和算圖。
