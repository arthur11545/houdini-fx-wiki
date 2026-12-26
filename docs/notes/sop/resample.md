---
title: Resample
note_id: sop-resample
category: sop
node_type: sop/resample
aliases: []
tags:
- Houdini
- Demon
summary: 重新分配曲線取樣點，控制線段長度並產生沿線參數。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/resample.html
---

# Resample

**Context／Operator：** `sop/resample`

重新分配曲線取樣點，控制線段長度並產生沿線參數。

## 運作原理

依曲線長度及設定重建取樣。Curve U Attribute 可寫出對應原曲線的單位參數，供後面控制沿線變化。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要重取樣的曲線或可轉成多邊形曲線的幾何。

</div>
<div markdown="1">

## Output

- 重取樣後的曲線；啟用時另有 Point `curveu` 等屬性。

</div>
</div>

## 使用重點

- Maximum Segment Length 與 Length 控制取樣密度。
- Curve U Attribute 指定沿線參數屬性。
- Resample by Polygon Edge 可保留分段邊的角點。

## Demon 專案中的用法

先為引導線增加可變形的點，再以 `curveu` 控制靠近起點較穩定、尾端擾動較強的效果。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Resample 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-59.png)

## 注意事項

重取樣會改變點數與編號；不能沿用未重新建立的跨幀點編號對應。
