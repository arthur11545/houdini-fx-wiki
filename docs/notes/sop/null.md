---
title: Null（SOP）
note_id: sop-null
category: sop
node_type: sop/null
aliases:
- OUT
- 輸出節點
tags:
- Houdini
- Demon
summary: 提供穩定的幾何輸出與路徑引用位置。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/null.html
---

# Null（SOP）

**Context／Operator：** `sop/null`

提供穩定的幾何輸出與路徑引用位置。

## 運作原理

通常直接傳遞輸入。把下游引用接到有固定名稱的 Null，便能在它上游增加處理而不必更改所有路徑。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要傳遞的 SOP 幾何。

</div>
<div markdown="1">

## Output

- 通常為未改變的輸入幾何。

</div>
</div>

## 使用重點

- Copy Input 控制是否傳遞輸入資料。
- Cache Input 可保存輸入於記憶體。

## Demon 專案中的用法

`OUT_Curve`、`geo_anim`、`OUT_PRT` 等節點作為不同製作段落的引用出口。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Null（SOP） 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-02-12.png)

## 注意事項

Null 的輸出名稱不等於磁碟快取；要保存可重新讀入的檔案，使用 [File Cache](file-cache.md)。
