---
title: Snippet
note_id: vop-snippet
category: vop
aliases: []
tags:
- Houdini
summary: 在 VOP 中執行 VEX 片段處理數值或幾何，變數與端口由片段和綁定方式決定。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/snippet.html
node_type: vop/snippet
---

# Snippet

## 運作原理

在 VOP 中執行 VEX 片段處理數值或幾何，變數與端口由片段和綁定方式決定。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

由片段的輸入變數與綁定定義。

</div>
<div markdown="1">

## Output

由片段修改的變數決定；實際端口依片段而異。

</div>
</div>

## 常用設定與使用重點

先確認外層執行 context、元素層級和輸入綁定。Demon 的來源遮罩片段依條件刪點；不是所有 Snippet 都有固定的端口列表。
