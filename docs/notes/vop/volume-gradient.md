---
title: Volume Gradient
note_id: vop-volume-gradient
category: vop
node_type: vop/volumegradientfile
aliases: [volumegradient, 體積梯度]
tags: [VOP, VEX, VDB, 梯度, SDF]
summary: 取得 scalar volume 數值增加最快的方向與變化率。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・圖解為概念示意
verified_on: 2026-12-16
favorite: true
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/volumegradientfile.html
  - https://www.sidefx.com/docs/houdini/vex/functions/volumegradient.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/volumegradient.html
---

# Volume Gradient

## 節點名稱

**Volume Gradient** · 現行 VOP operator type `volumegradientfile`。

!!! warning "同名舊節點"
    舊 `volumegradient` VOP 文件已標示 deprecated，並導向 `volumegradientfile`。載入舊場景時先確認實際 operator type。

## 簡單理解

在體積場內問：「往哪個方向走，數值增加最快？」答案是 vector 梯度。

## 運作原理

對 scalar volume 在指定位置採樣梯度。方向指向數值增加的方向，長度代表局部變化率；回傳值不保證是單位向量。

![圓形 density volume 剖面中的 P 與指向較高數值的 gradient 向量](../../assets/images/vop-volume-gradient/gradient-in-volume.svg)

圖中以中心數值較高的 density volume 示意，因此 `P` 的梯度指向中心。若改用負內正外的 SDF，梯度方向則朝外。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 項目 | 說明 |
| --- | --- |
| geometry | 體積來源 |
| primnum / volumename | volume 的 primitive 編號或名稱 |
| pos | 採樣位置 |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| 梯度 vector | 指向場值增加最快的方向；無效輸入可能回傳零向量 |

</div>
</div>

## 常用節點搭配

[VDB from Polygons](../vdb/vdb-from-polygons.md) 產生 SDF，再以 [Attribute Wrangle](../sop/attribute-wrangle.md) 或 VOP 採樣。僅需要方向時，在確認長度非零後 [Normalize](normalize.md)。

## 實際應用

檢視 SDF 表面附近的外向方向，或設計依場變化方向的引導。梯度只是取樣結果，不會自動把點投射到表面。

## 注意事項

- 平坦區域、無效輸入或 SDF 有效窄帶之外可能無法取得可用方向。
- 標準負內正外 SDF 的梯度朝外；在物體外側不代表「指向表面」。
- 密度場的梯度與速度場不同，不能直接把兩者當成同一種資料。
