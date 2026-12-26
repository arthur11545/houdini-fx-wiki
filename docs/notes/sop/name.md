---
title: Name
note_id: sop-name
category: sop
node_type: sop/name
aliases: []
tags:
- Houdini
- Demon
summary: 替點或 Primitive 設定名稱屬性，方便下游辨識幾何與體積場。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/name.html
---

# Name

**Context／Operator：** `sop/name`

替點或 Primitive 設定名稱屬性，方便下游辨識幾何與體積場。

## 運作原理

預設建立或修改字串屬性 `name`。對體積而言，名稱讓下游依欄位尋找資料；改名不會改變體素內的數值。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要命名的幾何；體積名稱通常設在 Primitive 層級。

</div>
<div markdown="1">

## Output

- 帶有指定名稱屬性的原幾何。

</div>
</div>

## 使用重點

- Class 決定名稱所屬層級。
- Attribute 指定屬性名稱；Name 指定要寫入的字串值。

## Demon 專案中的用法

角色中心線流程把向量 VDB 命名為 `vel`，再由後續 VOP 寫入朝向角色內部的方向。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Name 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-20.png)

## 注意事項

節點名稱與幾何的 `name` 屬性是不同資料；把場命名為 `vel` 並不會自動產生速度。
