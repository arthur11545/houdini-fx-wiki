---
title: Prune
note_id: solaris-usd-prune
category: solaris-usd
node_type: lop/prune
aliases: []
tags:
- Houdini
- Demon
summary: 在 USD Stage 中隱藏或停用選取的 prim，方便拆分顯示與算圖。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/prune.html
---

# Prune

**Context／Operator：** `lop/prune`

在 USD Stage 中隱藏或停用選取的 prim，方便拆分顯示與算圖。

## 運作原理

Make Invisible 寫入可見性意見；Deactivate 停用目標及其子層，讓後續 USD 遍歷不再處理它們。這些是圖層覆寫，不會刪除來源檔。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要篩選 prim 的 USD Stage。

</div>
<div markdown="1">

## Output

- 套用隱藏或停用意見後的 USD Stage。

</div>
</div>

## 使用重點

- Target Rules／Primitive Pattern 指定 prim 路徑。
- Method 選擇 Make Invisible 或 Deactivate。
- Prune Unselected 反轉篩選，只留下指定目標。

## Demon 專案中的用法

截圖把 Primitive Pattern 設為 /char，Method 設為 Deactivate，暫時排除角色，留下地面供這條分支算圖。

[SubLayer](sublayer.md) 組合場景後，接入 [Karma Physical Sky](karma-physical-sky.md) 與 [Dome Light](dome-light.md)，再以 [Prune](prune.md) 拆分分支。

![Demon 專案中 Prune 的節點或設定畫面](../../assets/images/demon-solaris/Snipaste_2026-12-27_02-24-19.png)

## 注意事項

停用父 prim 也會排除其子層。/char 是此場景的 USD prim 路徑；套用到其他場景前先檢查 Scene Graph。
