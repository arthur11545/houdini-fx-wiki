---
title: Volume Velocity
note_id: sop-volume-velocity
category: sop
node_type: sop/volumevelocity
aliases: []
tags:
- Houdini
- Demon
summary: 在輸入速度體積上加入固定速度、旋渦或 Curl Noise。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/volumevelocity.html
---

# Volume Velocity

**Context／Operator：** `sop/volumevelocity`

在輸入速度體積上加入固定速度、旋渦或 Curl Noise。

## 運作原理

先有速度場的取樣區域，再疊加程序速度。Time Dependent 決定 Noise 是否隨時間改變。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要修改的速度體積。
- 2：可選的速度取樣點來源。
- 3：可選遮罩，用於限制速度影響區域。

</div>
<div markdown="1">

## Output

- 加入程序速度後的速度體積。

</div>
</div>

## 使用重點

- Add Curl Noise 加入局部翻捲。
- Scale、Swirl Size 控制擾動強度與空間尺度。

## Demon 專案中的用法

曲線點的 `v` 先轉為體積，再加入隨時間變化的 Curl Noise，保留主流向並增加翻捲。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Volume Velocity 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-38-53.png)

## 注意事項

它修改速度場；要形成有時間累積的煙霧，仍須把場送進模擬。
