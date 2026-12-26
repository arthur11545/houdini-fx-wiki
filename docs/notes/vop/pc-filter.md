---
title: PC Filter
note_id: vop-pc-filter
category: vop
node_type: vop/pcfilter
aliases: [Point Cloud Filter, pcfilter, 點雲濾波]
tags: [VOP, VEX, 點雲, 加權平均]
summary: 對點雲查詢結果做距離加權濾波。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・範例待實測
verified_on: 2026-12-16
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/pcfilter.html
---

# PC Filter

## 節點名稱

**Point Cloud Filter** · VOP `pcfilter` · VEX `pcfilter()`。

## 簡單理解

把 [PC Open](pc-open.md) 找到的一群點，依距離做平滑加權，得到一個屬性值。

## 運作原理

靠近查詢中心的點權重較大，並非普通算術平均。官方給出的權重公式為 `w_i = 1-smooth(0, maxd*1.1, d_i)`，其中 `maxd` 是查詢結果中最遠點的距離。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 項目 | 說明 |
| --- | --- |
| handle | [PC Open](pc-open.md) 查詢結果 |
| channel | 需要濾波的屬性，例如 `Cd` 或 `v` |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| value | 平滑後的屬性值，型別必須符合來源 |

</div>
</div>

## 參數說明

搜尋半徑與點數上限由上游 [PC Open](pc-open.md) 決定。PC Filter 使用該結果濾波，不會另開一次搜尋。

## 常用節點搭配

[Point Cloud Open](pc-open.md) → Point Cloud Filter，再把結果寫入 `Cd` 或自訂屬性。

## 實際應用

將分散的顏色樣本轉成較平滑的過渡。可比較 8、16、32 個鄰近點的結果，記錄細節損失與平滑程度。

## 注意事項

- 過大的搜尋範圍可能混合原本應分開的形狀。
- 先確認來源 channel 存在且型別正確。
- 不要把濾波結果誤當成最近單一點的值。
