---
title: Attribute Transfer
note_id: sop-attribute-transfer
category: sop
node_type: sop/attribtransfer
aliases: []
tags:
- Houdini
- Demon
summary: 依空間距離，把來源幾何的屬性傳到另一份幾何。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/attribtransfer.html
---

# Attribute Transfer

**Context／Operator：** `sop/attribtransfer`

依空間距離，把來源幾何的屬性傳到另一份幾何。

## 運作原理

以鄰近來源元素的值加權插值，因此兩份幾何不必具有相同拓樸。Detail 屬性則直接複製。

目標幾何接在第一個端口，屬性來源接在第二個端口，處理後保留目標形狀。

## 使用重點

- Points 等屬性清單指定要轉移的名稱。
- [Distance](../vop/distance.md) Threshold 與 Blend Width 控制影響及過渡範圍。

## Demon 專案中的用法

動畫角色經 [Trail](trail.md) 算出 `v`，再把速度傳給隨角色變形的新來源點，讓新粒子帶有角色動態。

[查看製作流程](../project-log/demon/character-orbiting-particles.md)。

![Demon 專案中 Attribute Transfer 的節點或設定畫面](../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_02-29-50.png)

## 注意事項

這是空間近鄰轉移；來源太遠或半徑過大都可能讓結果偏離預期。
