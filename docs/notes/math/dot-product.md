---
title: Dot Product（內積）
note_id: math-dot-product
category: math
aliases: [dot, 點積, 內積, 夾角, 投影]
tags: [Math, Houdini, VOP]
summary: 透過純量結果判斷兩個方向的相似程度及投影。
created: 2026-12-19
updated: 2026-12-20
status: 官方文件已核對・圖解為概念示意
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/vex/functions/dot.html
  - https://www.sidefx.com/docs/houdini/vex/functions/normalize.html
---

# Dot Product（內積）

## 簡單理解

Dot Product 將兩個 [Vector](vector.md) 的對應分量相乘後相加，得到一個 Float，而不是 Vector。

A · B = Ax × Bx + Ay × By + Az × Bz

也可理解為 |A| × |B| × cos(θ)。θ 是兩個非零向量的夾角。

## 互動圖解

改變 A、B，觀察圖中的純量 Dot 結果。紫色箭頭只是 A 在 B 方向上的投影，並非 Dot 輸出的向量。

<div class="fx-math-lab" data-lab="dot">
  <p>互動示意需要啟用 JavaScript；下方筆記仍可正常閱讀。</p>
</div>

## 如何判讀

將兩個非零向量 [Normalize](../vop/normalize.md) 後，Dot 便等於 cos(θ)。

| Dot（已 [Normalize](../vop/normalize.md)） | 方向關係 |
| --- | --- |
| 1 | 同方向 |
| 0 | 垂直 |
| -1 | 反方向 |

原始未正規化的 Dot 不必介於 -1 到 1。若任一向量為零，Dot 為 0，但不能據此認為兩向量有 90° 夾角。

## 實際應用

- 比較粒子速度 v 與引導曲線 N，判斷是否朝相同方向移動。
- 將速度投影到指定方向，取得沿該方向的分量。
- 判斷面是否朝向某個方向；例如已正規化的表面法線與觀察方向。

若想取得垂直方向而非純量，使用 [Cross Product](cross-product.md)。
