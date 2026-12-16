---
title: Volume Visualization
note_id: sop-volume-visualization
category: sop
node_type: sop/volumevisualization
aliases: []
tags: [SOP, Demon]
summary: 在 Houdini 視窗中調整體積顯示方式。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumevisualization.html
---

# Volume Visualization

在 Houdini 視窗中調整體積顯示方式。

## 怎麼用

選 Smoke 模式並指定 Density Field 為 `density`；用 Density Scale 和 Ramp 檢查體積的可見程度。

## Demon 專案中的用法

Demon 用它預覽環繞角色的煙帶與內部層次。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

它控制視窗預覽，不能只憑此節點推斷最終渲染材質或燈光。
