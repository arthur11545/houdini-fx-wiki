---
title: Worley Noise
note_id: vop-worley-noise
category: vop
node_type: vop/worleynoise
aliases: [worleynoise, Cell Noise, 細胞噪波]
tags: [VOP, Noise, 粒子, 遮罩]
summary: 以空間中隨機分布的特徵點距離產生細胞狀 Noise。
created: 2026-12-19
updated: 2026-12-19
status: 官方文件已核對・範例待實測
verified_on: 2026-12-19
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/worleynoise.html
  - https://www.sidefx.com/docs/houdini/heightfields/vexsnippets.html
---

# Worley Noise

![Worley Noise VOP 節點及輸入輸出](../../assets/images/vop-worley-noise/node.webp)

## 簡單理解

把空間想成分布著許多隨機中心點的區域。Worley Noise 會計算目前位置與這些中心點的距離，產生類似細胞、石塊或裂紋的圖案。

## 運作原理

每個取樣位置都會找到附近的特徵點，並將距離由近到遠排序。最靠近同一個中心點的取樣位置，會得到相同的 `seed`。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 埠 | 說明 |
| --- | --- |
| pos | Noise 的取樣位置，常用 `P` 或 `rest` |
| freq | 頻率；提高頻率會使圖案更密集 |
| offset | 偏移 Noise 的取樣位置 |
| metric | 距離計算方式 |

</div>
<div markdown="1">

## Output

| 埠 | 說明 |
| --- | --- |
| dist1 | 最近特徵點的距離 |
| dist2 | 第二近的距離 |
| dist3 | 第三近的距離 |
| dist4 | 第四近的距離 |
| seed | 最近特徵點的整數種子，可用來區分細胞區域 |

</div>
</div>

## 參數說明

Metric 改變距離計算方式，也會改變細胞輪廓：Euclidean 為一般直線距離，Manhattan 為各軸距離絕對值之和，Chebyshev 為最大的單軸距離。

## 實際應用

- **細胞遮罩：** 使用 `dist1`，搭配 [Fit Range](fit-range.md) 調整數值。
- **裂紋或細胞邊界：** 使用 `dist2 - dist1`，差值越接近零，越接近相鄰細胞的分界。
- **分區隨機：** 將 `seed` 接到 [Random](random.md)，讓同一個細胞區域使用相同的隨機值，可用來控制粒子顏色、大小或刪除遮罩。
- **固定圖案：** 使用 `rest` 取樣，讓 Noise 不因幾何的位置變化而滑動。

## 注意事項

- `seed` 是輸出，不是用來調整 Noise 的輸入參數；不同細胞的 seed 通常不同，但並不保證完全唯一。
- `dist1` 至 `dist4` 是距離，不保證落在 0–1 之間；僅找出兩個特徵點時，後兩個距離未定義。
- Worley Noise 未做抗鋸齒處理；需要平滑的材質取樣時，可考慮 [Cellular Noise](cellular-noise.md)（二維抗鋸齒圖案）。
