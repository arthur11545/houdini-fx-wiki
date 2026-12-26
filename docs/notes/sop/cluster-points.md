---
title: Cluster Points
note_id: sop-cluster-points
category: sop
aliases: []
tags:
- Houdini
summary: 依位置或向量屬性的分布將點分成群，可建立 cluster 屬性與群中心，與依拓撲連通的分群不同。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/clusterpoints.html
node_type: sop/clusterpoints
---

# Cluster Points

## 運作原理

依位置或向量屬性的分布將點分成群，可建立 cluster 屬性與群中心，與依拓撲連通的分群不同。

## 常用設定與使用重點

確認分群使用的屬性、Clusters 與 Seed。先觀察群中心與分布，再用於 [Pyro Clustering](../pyro/pyro-clustering.md) 的來源與容器配置。
