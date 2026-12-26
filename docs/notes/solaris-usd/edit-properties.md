---
title: Edit Properties
note_id: solaris-usd-edit-properties
category: solaris-usd
node_type: lop/editproperties
aliases: []
tags:
- Houdini
- Demon
summary: 在下游圖層覆寫指定 USD 屬性，局部調整材質或場景資料。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/editproperties.html
---

# Edit Properties

在下游圖層覆寫指定 USD 屬性，局部調整材質或場景資料。

## 運作原理

選取 prim 的屬性並建立對應的 spare parameter，調整值後寫入較強的圖層意見。原始材質網路仍保留；若屬性有連線，需檢查連線是否優先於數值。

## 常用設定

- Primitives 指向實際要修改的 shader 或物件 prim。
- 從 Scene Graph Details 的屬性選擇 Edit Property，可建立對應編輯介面。
- 使用左側控制選單決定寫值或忽略；只改需要覆寫的項目。

## Demon 專案中的用法

覆寫地面材質乘法節點的 `inputs:in2`，調整地面發光倍率；FX 分支則把同一倍率歸零，避免地面自發光混入該分層。

![Demon 專案的 Edit Properties 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_02-30-49.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
