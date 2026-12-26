---
title: SubLayer
note_id: solaris-usd-sublayer
category: solaris-usd
node_type: lop/sublayer
aliases:
- Sublayer
tags:
- Houdini
- Demon
summary: 將 USD 檔案或其他 LOP 流程的圖層加入目前 Stage。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/sublayer.html
---

# SubLayer

**Context／Operator：** `lop/sublayer`

將 USD 檔案或其他 LOP 流程的圖層加入目前 Stage。

## 運作原理

把來源圖層納入 USD layer stack，依強弱意見合成相同 prim path 的內容；匯入時保留來源的 prim 結構。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要加入圖層的 Stage。
- 2：Sublayer Inputs 模式可接入其他 LOP 的多路圖層；檔案模式則由參數指定 USD 檔。

</div>
<div markdown="1">

## Output

- 加入或調整 sublayers 後的 USD Stage。

</div>
</div>

## 使用重點

- Sublayer Files／Sublayer Inputs 決定檔案或節點來源。
- 圖層順序影響同一屬性上哪個意見生效。

## Demon 專案中的用法

cam、ground、char 三個 SubLayer 依序組合相機、地面與角色，再接燈光。

[SubLayer](sublayer.md) 組合場景後，接入 [Karma Physical Sky](karma-physical-sky.md) 與 [Dome Light](dome-light.md)，再以 [Prune](prune.md) 拆分分支。

![Demon 專案中 SubLayer 的節點或設定畫面](../../assets/images/demon-solaris/Snipaste_2026-12-27_02-22-04.png)

## 注意事項

SubLayer 保留來源 prim 路徑；節點叫 char 不代表它自動建立 /char 父層。它與 SOP 的 [Object Merge](../sop/object-merge.md) 使用不同資料。
