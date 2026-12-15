---
title: PC Filter
note_id: vop-pc-filter
category: vop
node_type: vop/pcfilter
aliases: [Point Cloud Filter, pcfilter, 點雲濾波]
tags: [VOP, VEX, 點雲, 加權平均]
summary: 對點雲查詢結果做距離加權濾波。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・範例待實測
houdini_version: '官方線上文件 22.0；實測版本待確認'
verified_on: 2026-12-16
favorite: false
related: [vop-pc-open]
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/pcfilter.html
---

# PC Filter

## 節點名稱

**Point Cloud Filter** · VOP `pcfilter` · VEX `pcfilter()`。

## 簡單理解

把 PC Open 找到的一群點，依距離做平滑加權，得到一個屬性值。

## 運作原理

靠近查詢中心的點權重較大，並非普通算術平均。官方給出的權重公式為 `w_i = 1-smooth(0, maxd*1.1, d_i)`，其中 `maxd` 是查詢結果中最遠點的距離。[官方說明](https://www.sidefx.com/docs/houdini/nodes/vop/pcfilter.html)

## Input / Output

| 項目 | 說明 |
| --- | --- |
| handle | PC Open 查詢結果 |
| channel | 需要濾波的屬性，例如 `Cd` 或 `v` |
| value | 平滑後的屬性值，型別必須符合來源 |

## 參數說明

搜尋半徑與點數上限由上游 PC Open 決定。PC Filter 使用該結果濾波，不會另開一次搜尋。

## 常用節點搭配

`Point Cloud Open → Point Cloud Filter`，再把結果寫入 `Cd` 或自訂屬性。

## 實際應用

將分散的顏色樣本轉成較平滑的過渡。可比較 8、16、32 個鄰近點的結果，記錄細節損失與平滑程度。

## VEX 對應寫法

Point Wrangle，第二個輸入需有 vector `Cd`：

```vex
int h = pcopen(1, "P", @P, 0.5, 32);
if (pcnumfound(h) > 0) {
    vector filtered = pcfilter(h, "Cd");
    @Cd = filtered;
}
pcclose(h);
```

## 注意事項

- 過大的搜尋範圍可能混合原本應分開的形狀。
- 先確認來源 channel 存在且型別正確。
- 不要把濾波結果誤當成最近單一點的值。

## 官方文件連結

- [Point Cloud Filter VOP](https://www.sidefx.com/docs/houdini/nodes/vop/pcfilter.html)

## 適用 Houdini 版本

依官方線上 Houdini 22.0 文件，2026-12-16 核對；範例實測版本待確認。
