---
title: Attribute Delete
note_id: sop-attribute-delete
category: sop
node_type: sop/attribdelete
aliases: []
tags:
- Houdini
- Demon
summary: 刪除不需要的屬性，或反向指定要保留的屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/attribdelete.html
---

# Attribute Delete

**Context／Operator：** `sop/attribdelete`

刪除不需要的屬性，或反向指定要保留的屬性。

## 運作原理

依 Point、Vertex、Primitive、Detail 分別處理屬性名稱。開啟 Delete Non Selected 後，清單會成為保留名單。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要整理屬性的幾何。
- 2：可選參考幾何，搭配 Prepend with Attributes from Reference Geometry 提供屬性清單。

</div>
<div markdown="1">

## Output

- 幾何元素保留，指定屬性被刪除或保留下來。

</div>
</div>

## 使用重點

- Delete Non Selected 切換刪除清單與保留清單。
- 各層級的 Attributes 欄位分別指定名稱。

## Demon 專案中的用法

前射基礎粒子保留 `v`、`curveu_id`、`id`、`life`、`rest`、`age`；完成造型後再縮減輸出資料。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Attribute Delete 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-52-25.png)

## 注意事項

清理前先確認下游依賴的屬性；過早刪除 id、rest 或 v 會影響後續對應、Noise 或速度運算。
