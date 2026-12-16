---
title: Point Jitter
note_id: sop-point-jitter
category: sop
node_type: sop/pointjitter
aliases: []
tags: [SOP, Demon]
summary: 隨機微調輸入點的位置。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/pointjitter.html
---

# Point Jitter

隨機微調輸入點的位置。

## 怎麼用

接在點幾何之後，調整 Scale 與各軸強度，打散過於整齊的分布。

## Demon 專案中的用法

Demon 的曲線起點先散佈在圓上，再經 Point Jitter 偏移，避免每條引導線排得太規則。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

它改變的是位置；若後面要按點編號辨識每條線，應確認記錄 ID 的時機。
