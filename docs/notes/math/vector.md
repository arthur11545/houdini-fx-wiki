---
title: Vector（向量）
note_id: math-vector
category: math
aliases: [向量, Normalize, Length, Offset]
tags: [Math, Houdini, VOP]
summary: 理解向量的分量、方向、長度、相減與正規化。
created: 2026-12-19
updated: 2026-12-19
status: 官方文件已核對・圖解為概念示意
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/vex/lang
  - https://www.sidefx.com/docs/houdini/vex/functions/length.html
  - https://www.sidefx.com/docs/houdini/vex/functions/normalize.html
---

# Vector（向量）

## 簡單理解

Vector 是由 X、Y、Z 三個分量組成的資料。用於方向時，同時包含方向與長度；用於 `P` 時則代表位置。相同型別的資料也可以表示顏色 `Cd` 等，不一定是空間向量。

## 互動圖解

修改 A、B 的 XYZ，選擇運算方式，觀察輸出向量的方向與長度。可切換 3D、XY、XZ、YZ 視角。

<div class="fx-math-lab" data-lab="vector">
  <p>互動示意需要啟用 JavaScript；下方筆記仍可正常閱讀。</p>
</div>

## 基本運算

| 運算 | 意義 | 例子 |
| --- | --- | --- |
| A + B | 疊加位移 | (2, 3, 0) + (1, 0, 0) = (3, 3, 0) |
| A − B | 從 B 指向 A 的偏移量 | (8, 4, 0) − (5, 4, 0) = (3, 0, 0) |
| A × Float | 縮放向量 | (3, 0, 0) × 2 = (6, 0, 0) |
| Length | 向量的長度 | (3, 4, 0) 的長度為 5 |
| [Normalize](../vop/normalize.md) | 保留方向，長度變成 1 | (3, 4, 0) → (0.6, 0.8, 0) |

長度 = √(x² + y² + z²)。正規化是每個分量除以長度；零向量沒有方向，不能如此除以零。

## 實際應用

粒子 P − 曲線 P 得到以曲線為中心的偏移向量；乘上 Age 經 [Fit](../vop/fit-range.md) 後的倍率，可以調整旋轉半徑。兩個位置必須處於同一座標空間。

使用 [Dot Product](dot-product.md) 判斷方向關係，[Cross Product](cross-product.md) 取得垂直方向，[Matrix3](matrix3.md) 改變向量方向。

