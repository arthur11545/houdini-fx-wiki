---
title: Scatter
note_id: sop-scatter
category: sop
node_type: sop/scatter
aliases: []
tags: [SOP, Demon]
summary: 在輸入幾何上產生散佈點。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/scatter.html
---

# Scatter

在輸入幾何上產生散佈點。

## 怎麼用

接入圓、曲面或體積，在參數中設定點數或密度；輸出是可供後續複製或模擬使用的點。

## Demon 專案中的用法

在 Demon 裡，第一個 Scatter 產生引導曲線起點，另一個 Scatter 在複製的圓盤上建立 POP 來源點。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

若輸入幾何或散佈設定隨時間變動，點編號可能不穩定；需要固定識別時另外保存 ID。
