---
title: Pyro Clustering
note_id: pyro-clustering
category: pyro
node_type: workflow/pyro-clustering
aliases: [Pyro Cluster, Smoke Cluster, 煙火分群]
tags: [Pyro, DOP, Optimization, 分群]
summary: 將分散來源拆成多個獨立容器，避免以單一巨大容器模擬。
created: 2026-12-16
updated: 2026-12-19
status: 官方文件已核對・版本流程待確認
verified_on: 2026-12-16
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/pyro/clustering.html
  - https://www.sidefx.com/docs/houdini/dyno/distribute.html
---

# Pyro Clustering

## 節點名稱

這是一組 **Pyro Clustering 工作流程**，不是單一同名 SOP。官方文件描述 Pyro Cluster／Smoke Cluster shelf 工具、Cluster Points 與 DOP 容器的組合。

## 簡單理解

把空間中分散的煙火來源，拆成幾個較小的模擬區域，避免用一個大盒子包含大量空白空間。

## 運作原理

來源點先分群，各群對應獨立 fluid container。容器可重疊，但不交換 density 等模擬資料；視覺上的重疊不等於物理上的互通。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

| 項目 | 說明 |
| --- | --- |
| 來源點 | 待分群的發射來源 |
| 分群設定 | 決定來源如何分配至各容器 |

</div>
<div markdown="1">

## Output

| 項目 | 說明 |
| --- | --- |
| 模擬容器 | 各群獨立的容器 |
| volumes | 各容器匯出的體積資料 |

製作過程會另外產生發射用的 instance points 與控制容器位置的 cluster points。

</div>
</div>

## 參數說明

- **Clusters**：Cluster Points 的分群數量。
- **容器範圍與解析度**：影響覆蓋區域、成本及邊界表現。
- **Source 屬性與 rasterization**：確認每群使用正確的來源資料。

## 常用節點搭配

官方描述的流程包含 Scatter、Cluster Points、Pyro Source、Attribute Noise、來源體積化與 DOP smoke/pyro setup。

## 實際應用

適合研究長距離移動來源或分散煙柱。先以低解析度檢查各容器邊界、重疊區與來源分配，再比較單容器的成本與外觀。

## 注意事項

!!! warning "版本與 Sparse Pyro 的差異"
    官方 distributed simulation 文件指出：目前以 Sparse Pyro 為基礎的 shelf setup 不預設支援該文件描述的分散式模擬；其 dense DOP 流程需另行設定。不要把這篇當作現代 SOP Pyro Solver 的通用按鈕教學。

Clustering 的獨立容器與互相溝通邊界資料的 slicing 不同。是否適合某個 shot，需依煙火交互作用及分群邊界測試。
