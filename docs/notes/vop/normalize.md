---
title: Normalize
note_id: vop-normalize
category: vop
aliases: []
tags:
- Houdini
summary: 將非零向量縮放到長度一，保留方向。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/normalize.html
node_type: vop/normalize
---

# Normalize

## 運作原理

將非零向量縮放到長度一，保留方向；不會計算表面法線，也不會讓方向反轉。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

待正規化的 vector。

</div>
<div markdown="1">

## Output

相同方向、單位長度的 vector。

</div>
</div>

## 常用設定與使用重點

建立方向後再正規化，強度另外乘上倍率。零向量沒有可定義的單位方向，使用前先檢查長度。
