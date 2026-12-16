---
title: Attribute Wrangle
note_id: sop-attribute-wrangle
category: sop
node_type: sop/attribwrangle
aliases: []
tags: [SOP, Demon]
summary: 以 VEX 對每個指定層級的幾何元素讀寫屬性。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/attribwrangle.html
---

# Attribute Wrangle

以 VEX 對每個指定層級的幾何元素讀寫屬性。

## 怎麼用

選好 Run Over，再在 VEXpression 寫入屬性；例如 Point 模式的 `i@id_orig = @ptnum;` 為每點保存整數 ID。

## Demon 專案中的用法

Demon 的 `set_id` 用起點編號建立 `id_orig`；`set_density` 以 `f@density = @Cd.x;` 將色彩的 X 分量交給體積轉換。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

確認屬性的型別與 Point／Detail 層級；點編號不一定能跨重新散佈或刪點保持不變。
