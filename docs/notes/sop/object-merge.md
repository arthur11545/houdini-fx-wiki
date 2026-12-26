---
title: Object Merge
note_id: sop-object-merge
category: sop
node_type: sop/object_merge
aliases: []
tags:
- Houdini
- Demon
summary: 透過路徑讀入其他 SOP 或物件的幾何。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/object_merge.html
---

# Object Merge

**Context／Operator：** `sop/object_merge`

透過路徑讀入其他 SOP 或物件的幾何。

## 運作原理

每個 Object 欄位指定來源節點，再依 Transform 設定把資料放進目標座標空間。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 以 Object 路徑參數提供來源，通常不靠上游接線輸入。

</div>
<div markdown="1">

## Output

- 合併讀入的幾何與其屬性。

</div>
</div>

## 使用重點

- Object 指向來源 SOP 或物件。
- Transform 控制是否換算到目前物件或指定物件空間。

## Demon 專案中的用法

前射流程分別讀入基礎粒子、引導曲線；角色煙霧流程另讀入動畫角色建立碰撞場。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Object Merge 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-06-19.png)

## 注意事項

多份資料合用前先確認座標空間；[SubLayer](../solaris-usd/sublayer.md) 讀入的是 USD 圖層。
