---
title: Bind
note_id: vop-bind
category: vop
node_type: vop/bind
aliases:
- Bind Export
tags:
- Houdini
- Demon
summary: 在 VOP 中以名稱與型別讀取或寫出綁定屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/bind.html
---

# Bind

**Context／Operator：** `vop/bind`

在 VOP 中以名稱與型別讀取或寫出綁定屬性。

## 運作原理

讀取模式將目前元素的同名屬性提供給網路；啟用 Export 時可把輸入值寫回。屬性所在層級由外層執行 context 決定。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- Unbound or Export Value：寫出的值，或依設定在未綁定時使用的值。

</div>
<div markdown="1">

## Output

- Parameter：綁定到的屬性值。
- Is Parameter Bound：是否成功綁定屬性。

</div>
</div>

## 使用重點

- Name、Type 要與來源屬性對應。
- Export 決定是否寫出；Override Type with Input 可由輸入判定型別。

## Demon 專案中的用法

讀取 id_orig、rest、age 等屬性；環繞曲線流程也將隨機扭轉值以 twist 寫出。

[查看製作流程](../project-log/demon/surrounding-smoke.md)。

![Demon 專案中 Bind 的節點或設定畫面](../../assets/images/demon-surrounding-smoke/Snipaste_2026-12-16_23-17-22.png)

## 注意事項

Bind 讀取目前執行元素的屬性；要用另一份幾何的點編號讀值，使用 [Import Point Attribute](import-point-attribute.md)。
