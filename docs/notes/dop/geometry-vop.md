---
title: Geometry VOP（DOP）
note_id: dop-geometry-vop
category: dop
node_type: dop/geometryvop
aliases:
- Geometry VOP
- pop_force
tags:
- Houdini
- Demon
summary: 在 DOP 模擬中用 VOP／CVEX 讀寫幾何屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/dop/geometryvop.html
---

# Geometry VOP（DOP）

**Context／Operator：** `dop/geometryvop`

在 DOP 模擬中用 VOP／CVEX 讀寫幾何屬性。

## 運作原理

按 Run Over 對模擬幾何的元素執行內部 VOP。虛擬 Input 1–4 可另外指定 SOP 參考幾何，供查詢位置與屬性。

DOP 連線承接模擬資料；Inputs 頁籤的 Input 1–4 是 VOP 內部查詢來源，可指定 SOP Path，與外部 DOP 連線不同。

## 使用重點

- Run Over 決定 Points、Primitives、Vertices 或 Detail。
- Inputs 指定內部可查詢的參考來源。

## Demon 專案中的用法

`pop_force` 讀取引導曲線，`move_back_to_geo_` 讀取動畫角色，分別控制粒子前進、環繞及回拉位置。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Geometry VOP（DOP） 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-03-53.png)

## 注意事項

`pop_force` 是作者自訂名稱，實際類型是 Geometry VOP；其輸出 P 是位置修改，不應只看名稱便稱為 POP Force。
