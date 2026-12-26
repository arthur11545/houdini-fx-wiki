---
title: Cross Product（外積）
note_id: math-cross-product
category: math
aliases: [cross, 叉積, 外積, 垂直向量]
tags: [Math, Houdini, VOP]
summary: 取得垂直於兩向量的方向及其張成平行四邊形的面積。
created: 2026-12-19
updated: 2026-12-19
status: 官方文件已核對・圖解為概念示意
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/vex/functions/cross.html
  - https://www.sidefx.com/docs/houdini/vex/functions/normalize.html
---

# Cross Product（外積）

## 簡單理解

Cross Product 輸入兩個三維 [Vector](vector.md)，輸出一個同時垂直於 A 和 B 的向量。

方向遵循右手定則；交換 A、B，輸出方向便反轉。長度為 |A| × |B| × sin(θ)，也等於兩向量張成的平行四邊形面積。

## 互動圖解

修改 A、B 或交換兩者。圖中半透明平面是兩向量張成的平行四邊形，輸出箭頭是垂直方向。切換視角可看到不同的投影。

<div class="fx-math-lab" data-lab="cross">
  <p>互動示意需要啟用 JavaScript；下方筆記仍可正常閱讀。</p>
</div>

## 運算原理

- X = Ay × Bz − Az × By
- Y = Az × Bx − Ax × Bz
- Z = Ax × By − Ay × Bx

例如 A = (1, 0, 0)，B = (0, 1, 0)，A × B = (0, 0, 1)。交換順序後結果為 (0, 0, -1)。

## 實際應用

粒子 P − 曲線 P 取得徑向偏移，與曲線切線 N 做 Cross，可取得圍繞曲線的切向方向。若兩向量垂直且希望只保留方向，可 [Normalize](../vop/normalize.md) 結果。

兩向量平行、反平行或其中一個為零時，Cross 為零，沒有可用的垂直方向；需提供備用方向。

[Dot Product](dot-product.md) 回傳純量，[Cross Product](cross-product.md) 回傳 Vector。
