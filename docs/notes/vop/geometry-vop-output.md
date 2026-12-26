---
title: Geometry VOP Output
note_id: vop-geometry-vop-output
category: vop
aliases: []
tags:
- Houdini
summary: 將內部 VOP 計算結果寫回常用幾何屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/geometryvopoutput.html
node_type: vop/geometryvopoutput
---

# Geometry VOP Output

## 運作原理

將內部 VOP 計算結果寫回常用幾何屬性；P 表示位置，v 表示速度，兩者作用不同。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

P、Velocity（v）、Force（force）、Color（Cd）、Normal（N）。

</div>
<div markdown="1">

## Output

沒有供下游接線的輸出端；將結果寫回外層幾何屬性。

</div>
</div>

## 常用設定與使用重點

把結果接到需要修改的端口；改 P 是直接改位置，不能僅憑自訂節點名稱認定是在施力。
