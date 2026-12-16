---
title: Import Point Attribute
note_id: vop-import-point-attribute
category: vop
node_type: vop/importpoint
aliases: []
tags: [VOP, Demon]
summary: 依 point 編號讀取指定幾何的點屬性。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/importpoint.html
---

# Import Point Attribute

依 point 編號讀取指定幾何的點屬性。

## 怎麼用

指定來源、Attribute 名稱與 ptnum；依屬性型別選正確的 Signature，result 才是讀回的值。

## Demon 專案中的用法

Demon 讓 Near Point 的編號同時接到兩個 Import Point Attribute，分別讀中心點的 `P` 與 `pscale`。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

若來源、編號或型別錯誤，result 可能回傳 Default Value；可檢查 success 輸出。
