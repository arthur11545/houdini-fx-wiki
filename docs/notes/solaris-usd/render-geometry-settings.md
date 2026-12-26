---
title: Render Geometry Settings
note_id: solaris-usd-render-geometry-settings
category: solaris-usd
node_type: lop/rendergeometrysettings
aliases: []
tags:
- Houdini
- Demon
summary: 為指定物件設定 Karma 渲染屬性，例如 LPE 標籤與發光取樣。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/rendergeometrysettings.html
---

# Render Geometry Settings

為指定物件設定 Karma 渲染屬性，例如 LPE 標籤與發光取樣。

## 運作原理

將渲染器專用屬性寫到選取 prim，Karma 的相關設定可沿階層繼承。作用範圍是 Primitives 選到的物件，與全場景 [Karma Render Settings](karma-render-settings.md) 不同。

## 常用設定

- Primitives 限定需要覆寫的幾何。
- LPE Tag 可替光路事件加上可辨識標籤。
- Efficient Emissive／Emission Sampling：Yes 明確作為光源取樣，No 關閉此取樣方式，Auto 交由 Karma 判斷。它不會關閉材質 Emission。

## Demon 專案中的用法

粒子設定 `LPE Tag = particles` 並啟用高效率發光取樣，再以 `CV.*<L.'particles'>` 分離其對煙霧的照明。材質本身仍需有 Emission 才會發光。

![Demon 專案的 Render Geometry Settings 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-51-04.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
