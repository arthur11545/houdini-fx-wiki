---
title: Attribute VOP
note_id: sop-attribute-vop
category: sop
node_type: sop/attribvop
aliases: []
tags: [SOP, Demon]
summary: 用 VOP 接線計算並輸出幾何屬性。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/attribvop.html
---

# Attribute VOP

用 VOP 接線計算並輸出幾何屬性。

## 怎麼用

設定 Run Over 與輸入幾何，進入節點內連接運算，將要寫回的結果接到 Geometry VOP Output。

## Demon 專案中的用法

Demon 的 `set_gradient` 在 VOP 內計算距離與 Noise 並刪點；後續 VOP 也用於混合位置與整理拖尾。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

VOP 內讀取另一個輸入時，要核對資料來源和 point 編號；接線看似完整仍須檢查輸出。
