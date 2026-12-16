---
title: POP Source
note_id: pop-pop-source
category: pop
node_type: dop/popsource
aliases: []
tags: [POP, Demon]
summary: 在 POP 模擬中從指定幾何發射粒子。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/dop/popsource.html
---

# POP Source

在 POP 模擬中從指定幾何發射粒子。

## 怎麼用

指定來源幾何或使用輸入，設定發射方式與 Birth Rate；需要後續運動時把輸出接到 POP 節點鏈。

## Demon 專案中的用法

Demon 從先前建立的破碎圓盤點發射粒子，再讓自訂 move VOP 讀取環繞曲線引導運動。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

發射密度、生命與繼承屬性必須依場景確認；本專案截圖沒有顯示完整 Birth 設定。
