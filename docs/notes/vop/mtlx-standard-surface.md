---
title: MtlX Standard Surface
note_id: vop-mtlx-standard-surface
category: vop
node_type: vop/mtlxstandard_surface
aliases: []
tags:
- Houdini
- Demon
summary: 以 MaterialX 建立包含漫反射、反射、透射與自發光的表面材質。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/mtlxstandard_surface.html
---

# MtlX Standard Surface

以 MaterialX 建立包含漫反射、反射、透射與自發光的表面材質。

## 運作原理

各材質成分由權重與顏色組合成 surface shader。本案關閉 Base 與 Specular，只使用 Emission 產生粒子亮度，顏色取自 [USD Prim Var Reader](usd-prim-var-reader.md)。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 可接入各材質參數；此圖使用 `emission_color` 接收 Float 3 顏色資料。

</div>
<div markdown="1">

## Output

- `out`：surface shader，接到材質的 surface 輸出。

</div>
</div>

## 常用設定

- Base／Base Color 控制漫反射。
- Specular 與 Roughness 控制反射強度與模糊程度。
- Emission 控制自發光強度，Emission Color 控制顏色。
- 發光幾何的照明取樣可另外用 [Render Geometry Settings](../solaris-usd/render-geometry-settings.md) 控制。

![Demon 專案的 MtlX Standard Surface 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-45-04.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
