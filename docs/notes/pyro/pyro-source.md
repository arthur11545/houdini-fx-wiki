---
title: Pyro Source
note_id: pyro-pyro-source
category: pyro
aliases: []
tags:
- Houdini
summary: 把幾何轉成適合煙火來源的點，並建立密度、溫度等所需屬性。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/pyrosource.html
node_type: sop/pyrosource
---

# Pyro Source

## 運作原理

把幾何轉成適合煙火來源的點，並建立密度、溫度等所需屬性；之後還需體積化並交給求解器。

## 常用設定與使用重點

Mode 決定保留來源點或重新散點；初始化預設只是起點。核對輸出的屬性名稱與 [Volume Rasterize Attributes](../sop/volume-rasterize-attributes.md)、[Pyro Solver](pyro-solver.md) 的欄位映射。
