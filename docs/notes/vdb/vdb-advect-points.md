---
title: VDB Advect Points
note_id: vdb-advect-points
category: vdb
node_type: sop/vdbadvectpoints
aliases: [點平流, VDB 點位移]
tags: [SOP, VDB, 速度場, 平流]
summary: 沿 vector VDB 速度場移動點，亦可投射或約束在表面。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・單一速度場選取已實測
verified_on: 2026-12-18
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html
---

# VDB Advect Points

## 節點名稱

**VDB Advect Points** · SOP `vdbadvectpoints`。

## 簡單理解

用 VDB 速度場推動點；搭配 closest-point field 時，也能讓點沿表面移動。

## 運作原理

節點對目前輸入的點做位移。它本身不保存上一幀結果，所以播放時間軸不會自動累積運動。需要連續平流時，將它放在 Solver 的回饋流程中。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| Input | 內容 |
| --- | --- |
| 1 | 待移動的點 |
| 2 | vector-valued velocity VDB |
| 3 | 投射用 closest-point VDB；依模式選用 |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| 幾何 | 移動後的點 |
| 流線 | 開啟 **Output Streamlines** 時產生 |

</div>
</div>

## 參數說明

| 參數 | 用途 |
| --- | --- |
| Operation | Advection、Projection、Constrained Advection |
| Velocity VDB | 選取第二個 input 的速度 VDB；只有一個向量場時可留空 |
| Timestep | 此次移動的時間，單位為秒 |
| Substeps | 提高平流步進精度 |
| Integration | 選擇積分方法 |

## 常用節點搭配

- 速度分成三個 scalar volume 時，先確認格式並用 VDB Vector Merge 整合。
- 表面約束：VDB from Polygons 產生 SDF，再用 VDB Analysis 建立 closest-point field。
- 累積動畫：以 Solver SOP 的上一幀幾何作為點輸入。

## 實際應用

製作沿速度場的細線或移動點。先用簡單、固定方向的速度場確認位移方向，再使用複雜流場。

## 注意事項

第三個輸入要求 closest-point vector field，不能直接以 scalar SDF 代替。模擬結果也受 timestep、場的解析度與有效區域影響。

Houdini 21.0.440 單一向量 VDB 測試：第二個 input 接名為 `vel` 的 VDB，Velocity VDB 欄位留空時，測試點沿場移動；填 `@name=vel` 得到相同位移。直接填 `vel` 則出現 `Invalid group`。這裡留空的是**選取欄位**，第二個 input 仍必須接入向量速度場。
