---
title: Local Scheduler
note_id: pdg-top-local-scheduler
category: pdg-top
aliases: []
tags:
- Houdini
summary: 在本機安排 PDG 工作，同時執行幾個工作由資源 slot 決定。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/top/localscheduler.html
node_type: top/localscheduler
---

# Local Scheduler

## 運作原理

在本機安排 PDG 工作，同時執行幾個工作由資源 slot 決定；每個工作的執行緒數是另一項限制。

## 常用設定與使用重點

Total Slots 與 Slots per Work Item 控制併行工作量，Houdini Max Threads 控制個別 Houdini 工作的執行緒。以記憶體與 CPU 可負擔範圍安排 [ROP Fetch](rop-fetch.md)。
