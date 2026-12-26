---
title: Matrix3（3×3 矩陣）
note_id: math-matrix3
category: math
aliases: [矩陣, 九宮格, 旋轉矩陣, Matrix, Rotation]
tags: [Math, Houdini, VOP]
summary: 理解九個數值、向量乘矩陣，以及旋轉和縮放的座標轉換。
created: 2026-12-19
updated: 2026-12-19
status: 官方文件已核對・圖解為概念示意
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/vex/lang
  - https://www.sidefx.com/docs/houdini/vex/functions/set.html
  - https://www.sidefx.com/docs/houdini/hom/hou/Matrix4.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/rotate.html
---

# Matrix3（3×3 矩陣）

## 九宮格是什麼？

Matrix3 由九個數值組成。在 Houdini 的 Vector × Matrix 順序下，可以把每一列想成原本的 X、Y、Z 單位軸，經過轉換後會指向哪裡。

| 原始軸 | 新 X | 新 Y | 新 Z |
| --- | ---: | ---: | ---: |
| X | 1 | 0 | 0 |
| Y | 0 | 1 | 0 |
| Z | 0 | 0 | 1 |

上表為 Identity Matrix（單位矩陣），三個軸不變，任何向量乘上它也不變。

## 互動圖解

輸入原始向量及九宮格數值，對照轉換前後的位置、方向與長度。可選擇旋轉軸與角度自動建立矩陣，也可手動編輯九個數字。兩張圖使用相同座標尺度。

<div class="fx-math-lab" data-lab="matrix">
  <p>互動示意需要啟用 JavaScript；下方筆記仍可正常閱讀。</p>
</div>

## 為什麼 Vector 只有三個數值，Matrix 需要九個？

Vector × Vector 是對應分量相乘：X 只影響 X，Y 只影響 Y，Z 只影響 Z。

Matrix 能讓每個原始分量影響任意輸出分量。例如把原始 X 的部分數值傳給新 Y，因此三個原始分量各自影響三個輸出分量，需要 3 × 3 個數值。

## 為什麼要乘矩陣？

在 Houdini 的列向量（row vector）慣例，向量放在矩陣左側。每個輸出分量就是原始向量與矩陣對應直欄的 [Dot Product](dot-product.md)。

- 新 X = x × m00 + y × m10 + z × m20
- 新 Y = x × m01 + y × m11 + z × m21
- 新 Z = x × m02 + y × m12 + z × m22

也可想成以原來的 x、y、z 為權重，將矩陣的三個列向量重新組合。

### 單位、縮放、旋轉

| 矩陣（每組括號為一列） | 向量 (2, 4, 6) 的結果 |
| --- | --- |
| (1,0,0) (0,1,0) (0,0,1) | (2,4,6)：不變 |
| (2,0,0) (0,1,0) (0,0,1) | (4,4,6)：X 縮放兩倍 |
| (0,1,0) (-1,0,0) (0,0,1) | (-4,2,6)：繞 Z 正向旋轉 90° |

純旋轉改變方向、保留向量長度。任意編輯矩陣也可能造成縮放、剪切、反射或投影，不一定是旋轉。Matrix3 不直接包含獨立平移，平移需另外加上位置或採用適當的 4×4 矩陣。

## Houdini 實際應用：粒子繞曲線旋轉

1. 粒子 P − 曲線 P：取得偏移向量。
2. [Normalize](../vop/normalize.md) 曲線切線 N，作為 [Rotate](../vop/rotate.md) 的 axis。
3. 使用 Angle（弧度），從單位矩陣建立旋轉矩陣。
4. 偏移向量 × 旋轉矩陣：執行旋轉。
5. 加回曲線 P：將粒子帶回曲線所在位置。

[Rotate](../vop/rotate.md) 負責定義轉換規則，[Multiply](../vop/multiply.md) 負責把規則套用到向量上。偏移向量先乘上 Age 經 [Fit](../vop/fit-range.md) 後的倍率，可以保留其方向並調整旋轉半徑。Curveu 與 Angle 的關係可控制纏繞圈數；使用 Age 可控制隨時間的相位變化。

旋轉軸必須是非零單位向量，Angle 使用弧度（90° = π/2）。如果使用其他已包含縮放或剪切的矩陣作為 [Rotate](../vop/rotate.md) 輸入，不保證最終長度不變。
