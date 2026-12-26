---
title: Dome Light
note_id: solaris-usd-dome-light
category: solaris-usd
node_type: lop/domelight
aliases: []
tags:
- Houdini
- Demon
summary: 從場景周圍向內照明，可搭配環境貼圖。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/domelight.html
---

# Dome Light

**Context／Operator：** `lop/domelight`

從場景周圍向內照明，可搭配環境貼圖。

## 運作原理

建立或編輯 USD Dome Light，使用整個環境方向上的光線；指定環境貼圖時，各方向亮度與顏色來自貼圖。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 可接入既有 USD Stage。

</div>
<div markdown="1">

## Output

- 包含建立或編輯後 Dome Light 的 USD Stage。

</div>
</div>

## 使用重點

- Texture File 指定環境貼圖。
- Intensity、Exposure 控制亮度；Transform 可旋轉環境方向。

## Demon 專案中的用法

Demon 的燈光流程在 [Karma Physical Sky](karma-physical-sky.md) 後接 Dome Light，作者標註此層使用 HDRI。

[SubLayer](sublayer.md) 組合場景後，接入 [Karma Physical Sky](karma-physical-sky.md) 與 [Dome Light](dome-light.md)，再以 [Prune](prune.md) 拆分分支。

![Demon 專案中 Dome Light 的節點或設定畫面](../../assets/images/demon-solaris/Snipaste_2026-12-27_02-22-04.png)

## 注意事項

HDRI 路徑與貼圖內容未在截圖中展開；此筆記只記錄已提供的用途。
