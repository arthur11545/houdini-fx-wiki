---
title: Pyro Clustering
note_id: pyro-clustering
category: pyro
node_type: workflow/pyro-clustering
aliases: [Pyro Cluster, Smoke Cluster, 煙火分群]
tags: [Pyro, DOP, Optimization, 分群]
summary: 將分散來源拆成多個獨立容器，避免以單一巨大容器模擬。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・版本流程待確認
houdini_version: '官方線上文件 22.0；傳統 DOP clustering 工作流程'
verified_on: 2026-12-16
favorite: false
related: [top-wedge, top-rop-fetch]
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

來源點先分群，各群對應獨立 fluid container。容器可重疊，但不交換 density 等模擬資料；視覺上的重疊不等於物理上的互通。[官方 clustering 文件](https://www.sidefx.com/docs/houdini/pyro/clustering.html)

## Input / Output

Input 是來源點及分群設定；中間有發射用 instance points 與控制容器位置的 cluster points；Output 是多個模擬容器及其匯出的 volumes。

## 參數說明

- **Clusters**：Cluster Points 的分群數量。
- **容器範圍與解析度**：影響覆蓋區域、成本及邊界表現。
- **Source 屬性與 rasterization**：確認每群使用正確的來源資料。

## 常用節點搭配

官方描述的流程包含 Scatter、Cluster Points、Pyro Source、Attribute Noise、來源體積化與 DOP smoke/pyro setup。

## 實際應用

適合研究長距離移動來源或分散煙柱。先以低解析度檢查各容器邊界、重疊區與來源分配，再比較單容器的成本與外觀。

## VEX 對應寫法

不適用於單一等價函式。VEX 可以輔助來源與分群屬性，但無法用一段 point wrangle 取代完整 Pyro 求解流程。

## 注意事項

!!! warning "版本與 Sparse Pyro 的差異"
    官方 distributed simulation 文件指出：目前以 Sparse Pyro 為基礎的 shelf setup 不預設支援該文件描述的分散式模擬；其 dense DOP 流程需另行設定。不要把這篇當作現代 SOP Pyro Solver 的通用按鈕教學。

Clustering 的獨立容器與互相溝通邊界資料的 slicing 不同。是否適合某個 shot，需依煙火交互作用及分群邊界測試。[官方分散式模擬文件](https://www.sidefx.com/docs/houdini/dyno/distribute.html)

## 官方文件連結

- [Clustering smoke and pyro simulations](https://www.sidefx.com/docs/houdini/pyro/clustering.html)
- [Distributing simulations](https://www.sidefx.com/docs/houdini/dyno/distribute.html)

## 適用 Houdini 版本

2026-12-16 核對官方線上 Houdini 22.0 文件。此篇限定傳統 DOP clustering 概念；使用者實際 Houdini 版本、shelf 是否存在及重建步驟均待確認。
