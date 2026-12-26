---
title: Find Attribute Value
note_id: vop-find-attribute-value
category: vop
node_type: vop/findattribval
aliases: [findattribval, 屬性值搜尋]
tags: [VOP, 屬性, ID, 粒子]
summary: 依整數或字串屬性值尋找對應的元素編號。
created: 2026-12-19
updated: 2026-12-19
status: 官方文件已核對・範例待實測
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/findattribval.html
---

# Find Attribute Value

![Find Attribute Value VOP 節點及輸入輸出](../../assets/images/vop-find-attribute-value/node.webp)

## 簡單理解

知道一個屬性的數值或名稱，反過來找出它屬於哪一個點、Primitive 或 Vertex。

例如知道粒子的 `id = 42`，但不知道目前的 Point Number，就可以用這個節點查出對應的點編號。

## 運作原理

在指定 Geometry 中，依 Attribute Class、Attribute Name 和 Search Value 搜尋符合條件的元素，回傳它的索引。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 埠 | 說明 |
| --- | --- |
| filename | 要查詢的幾何來源，可使用 SOP 路徑 |
| atype | 屬性層級，例如 Point、Primitive、Vertex |
| attrib | 要比對的屬性名稱，例如 `id` 或 `name` |
| searchvalue | 要尋找的整數或字串值 |

</div>
<div markdown="1">

## Output

| 埠 | 說明 |
| --- | --- |
| elemid | 符合條件的元素編號（Integer）；找不到回傳 `-1` |

</div>
</div>

## 實際應用

粒子刪除或重新排序後，Point Number 可能改變，但原本的 `id` 可以保留。用 `id` 查詢另一份 Geometry 的點編號，再把 `elemid` 接到 [Get Attribute](get-attribute.md) 或 [Import Point Attribute](import-point-attribute.md)，取得對應點的 `P`、`v` 或其他屬性。

## 注意事項

- 回傳的是元素編號，不是搜尋的屬性值。
- 搜尋值的型別須與節點 Signature 及來源屬性一致；不支援以 Float 做此類搜尋。
- 多個元素可能具有相同屬性值；需要逐一取得時，搭配 [Find Attribute Value Count](find-attribute-value-count.md) 和 [Find Attribute Value by Index](find-attribute-value-by-index.md)。
- 先排除 `elemid = -1`，再讀取其他屬性。
