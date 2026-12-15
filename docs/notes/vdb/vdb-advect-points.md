---
title: VDB Advect Points
note_id: vdb-advect-points
category: vdb
node_type: sop/vdbadvectpoints
aliases: [點平流, VDB 點位移]
tags: [SOP, VDB, 速度場, 平流]
summary: 沿 vector VDB 速度場移動點，亦可投射或約束在表面。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・流程待實測
houdini_version: '官方線上文件 22.0；自 12.5 提供；實測待確認'
verified_on: 2026-12-16
favorite: false
related: [vop-volume-gradient]
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html
---

# VDB Advect Points

## 節點名稱

**VDB Advect Points** · SOP `vdbadvectpoints`。

## 簡單理解

用 VDB 速度場推動點；搭配 closest-point field 時，也能讓點沿表面移動。

## 運作原理

節點對目前輸入的點做位移。它本身不保存上一幀結果，所以播放時間軸不會自動累積運動。需要連續平流時，將它放在 Solver 的回饋流程中。[官方說明](https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html)

## Input / Output

| Input | 內容 |
| --- | --- |
| 1 | 待移動的點 |
| 2 | vector-valued velocity VDB |
| 3 | 投射用 closest-point VDB；依模式選用 |

Output 通常是移動後的幾何；開啟 **Output Streamlines** 時可產生流線。

## 參數說明

| 參數 | 用途 |
| --- | --- |
| Operation | Advection、Projection、Constrained Advection |
| Velocity VDB | 指定速度 VDB |
| Timestep | 此次移動的時間，單位為秒 |
| Substeps | 提高平流步進精度 |
| Integration | 選擇積分方法 |

## 常用節點搭配

- 速度分成三個 scalar volume 時，先確認格式並用 VDB Vector Merge 整合。
- 表面約束：VDB from Polygons 產生 SDF，再用 VDB Analysis 建立 closest-point field。
- 累積動畫：以 Solver SOP 的上一幀幾何作為點輸入。

## 實際應用

製作沿速度場的細線或移動點。先用簡單、固定方向的速度場確認位移方向，再使用複雜流場。

## VEX 對應寫法

待確認：完整節點包含積分、投射與約束模式，這裡不提供宣稱完全等價的單行 VEX。

## 注意事項

第三個輸入要求 closest-point vector field，不能直接以 scalar SDF 代替。模擬結果也受 timestep、場的解析度與有效區域影響。

## 官方文件連結

- [VDB Advect Points SOP](https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html)

## 適用 Houdini 版本

官方線上 Houdini 22.0 文件，2026-12-16 核對；文件標示自 12.5 提供。節點設定與動畫流程尚未實測。
