---
title: Volume Trail
note_id: sop-volume-trail
category: sop
node_type: sop/volumetrail
aliases: []
tags:
- Houdini
- Demon
summary: 從取樣點沿速度體積畫出流線，檢查場的流向與強弱。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/volumetrail.html
---

# Volume Trail

**Context／Operator：** `sop/volumetrail`

從取樣點沿速度體積畫出流線，檢查場的流向與強弱。

## 運作原理

在空間中反覆取樣速度並延伸線段，形成 polygon streamers；顏色可依速度大小視覺化。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：流線起點。
- 2：提供空間速度的體積場。

</div>
<div markdown="1">

## Output

- 沿場延伸的流線；啟用視覺化時可帶有 Cd。

</div>
</div>

## 使用重點

- Advection Method 決定以時間或距離定義線長。
- Trail Length 控制流線長度；Use CFL 調整步進。
- Max Steps 限制線段數。

## Demon 專案中的用法

角色中心場與前射煙霧速度場都用它檢查方向；前射流程先在切片上 [Scatter](scatter.md)，再畫出流線。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Volume Trail 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-39-20.png)

## 注意事項

流線是場的檢查幾何，不代表已完成粒子或煙霧的時間模擬。
