---
title: PC Open
note_id: vop-pc-open
category: vop
node_type: vop/pcopen
aliases: [Point Cloud Open, pcopen, 點雲搜尋]
tags: [VOP, VEX, 點雲]
summary: 依搜尋半徑與點數上限建立點雲查詢 handle。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・範例待實測
verified_on: 2026-12-16
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/pcopen.html
  - https://www.sidefx.com/docs/houdini/vex/functions/pcopen.html
---

# PC Open

## 節點名稱

**Point Cloud Open** · VOP `pcopen` · VEX `pcopen()`。

## 簡單理解

在某個位置附近找一批點，拿到代表這次查詢的 `handle`，供後續讀取或濾波使用。

## 運作原理

搜尋 `radius` 內最多 `maxpoints` 個最近點。回傳的是整數 handle，並非 point 編號陣列；可交給 [PC Filter](pc-filter.md)，或以 `pciterate()` 逐點讀取。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 輸入 / 參數 | 說明 |
| --- | --- |
| file / opinput | 點雲來源；VEX 可使用 SOP 輸入編號 |
| pchannel | 位置屬性名稱，常用 `P` |
| P | 查詢中心 |
| radius | 搜尋半徑 |
| maxpoints | 最多回傳的點數 |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| handle | 後續點雲操作使用的控制代碼 |

</div>
</div>

## 常用節點搭配

Point Cloud Open → [Point Cloud Filter](pc-filter.md) → [Bind Export](bind.md)。

## 實際應用

從另一群點讀取平滑顏色或速度。先以少量點、固定半徑測試，並查看 `found` 是否為零，再增加點數。

## 注意事項

- 範例 `0.5` 使用場景單位，必須配合幾何尺度調整。
- 搜尋同一份輸入時，查詢點自身可能包含在結果內。
- 來源屬性與位置應先確認，零筆結果時保留原值。
