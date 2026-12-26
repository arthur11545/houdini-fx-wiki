---
title: Material Library
note_id: solaris-usd-material-library
category: solaris-usd
node_type: lop/materiallibrary
aliases: []
tags:
- Houdini
- Demon
summary: 把 shader VOP 網路轉成 USD 材質，並可指定到場景物件。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/materiallibrary.html
---

# Material Library

把 shader VOP 網路轉成 USD 材質，並可指定到場景物件。

## 運作原理

在對應的材質 Builder 中建立 shader，再將其轉成 USD Material。建立材質與綁定物件是兩件事；需要同時確認材質路徑與 Geometry Path。

## 常用設定

- Material VOP 選擇要匯出的材質網路。
- Material Path Prefix 與 Material Path 決定 USD 材質位置。
- Assign to Geometry 啟用後，以 Geometry Path 指定綁定對象。

## Demon 專案中的用法

煙霧綁定 `FX_smoke`，粒子綁定 `prt_emission`。煙霧使用 [Karma Pyro Shader](../vop/karma-pyro-shader.md)，粒子使用 [MtlX Standard Surface](../vop/mtlx-standard-surface.md)。

![Demon 專案的 Material Library 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-19-41.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
