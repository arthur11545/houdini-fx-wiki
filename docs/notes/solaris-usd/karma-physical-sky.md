---
title: Karma Physical Sky
note_id: solaris-usd-karma-physical-sky
category: solaris-usd
node_type: lop/karmaphysicalsky
aliases: []
tags:
- Houdini
- Demon
summary: 建立包含天空與太陽光的 Karma 照明組合。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/karmaphysicalsky.html
---

# Karma Physical Sky

**Context／Operator：** `lop/karmaphysicalsky`

建立包含天空與太陽光的 Karma 照明組合。

## 運作原理

將程序天空與遠距太陽光整合，用太陽高度、方位等設定控制日光方向及天空照明。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 可接入既有 USD Stage，將照明 prim 加入同一場景。

</div>
<div markdown="1">

## Output

- 帶有天空與太陽照明的 USD Stage。

</div>
</div>

## 使用重點

- Solar Altitude、Solar Azimuth 控制太陽方向。
- Intensity、Exposure 控制整組照明亮度。

## Demon 專案中的用法

角色與地面組合後加入 Karma Physical Sky，作者標註用它提供側光，後面再接 [Dome Light](dome-light.md)。

[SubLayer](sublayer.md) 組合場景後，接入 [Karma Physical Sky](karma-physical-sky.md) 與 [Dome Light](dome-light.md)，再以 [Prune](prune.md) 拆分分支。

![Demon 專案中 Karma Physical Sky 的節點或設定畫面](../../assets/images/demon-solaris/Snipaste_2026-12-27_02-22-04.png)

## 注意事項

它建立的是照明組合；專案截圖未展示各項參數，不能由節點位置推定具體亮度或天空設定。
