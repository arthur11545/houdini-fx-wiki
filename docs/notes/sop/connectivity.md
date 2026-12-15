---
title: Connectivity
note_id: sop-connectivity
category: sop
node_type: sop/connectivity
aliases: [連通性, class 分類]
tags: [SOP, Attribute, RBD, 連通性]
summary: 依拓樸連通關係，把幾何分成具有 class 值的區塊。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・流程待實測
houdini_version: '官方線上文件 22.0；實測版本待確認'
verified_on: 2026-12-16
favorite: true
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/connectivity.html
---

# Connectivity

## 節點名稱

**Connectivity** · SOP `connectivity`。

## 簡單理解

為每一塊連在一起的幾何貼上編號，常用屬性名稱是 `class`。

## 運作原理

在一般 primitive 模式下，共享 point 的 primitives 會被視為連通。節點產生分類屬性，不會自動建立獨立 SOP 分支或打包物件。位置看似重疊，但未共享 point 的幾何，不應僅憑畫面判斷連通。[官方說明](https://www.sidefx.com/docs/houdini/nodes/sop/connectivity.html)

## Input / Output

Input 為待分類幾何；Output 保留幾何並新增 point 或 primitive 分類屬性，取決於 Connectivity Type。

## 參數說明

| 參數 | 說明 |
| --- | --- |
| Connectivity Type | Point 或 Primitive |
| Attribute | 分類名稱，預設 `class` |
| Attribute Type | 整數或字串 |
| Seam Group | 在 primitive 模式指定額外拓樸邊界 |
| Use UV Connectivity | 以 vertex UV 關係判定，不能直接套用 point UV 的假設 |

## 常用節點搭配

`Connectivity → Color` 用來視覺檢查分類；或把 `class` 交給 For-Each Named Primitive 的 piece attribute 設定。

## 實際應用

合併兩個互不連通的 polygon 物件，設為 Primitive Connectivity，在 Geometry Spreadsheet 查看 `class`。再用 Fuse 改變連接關係，觀察結果。

## VEX 對應寫法

下列是 **Connectivity 之後** 的 Primitive Wrangle，只用分類上色，不是重新實作連通搜尋。前提是 integer primitive `class` 已存在。

```vex
@Cd = rand(i@class);
```

## 注意事項

- `class` 是本次分類結果，不保證拓樸改變後仍維持相同編號。
- 請確認屬性在 point 還是 primitive 層級。
- 連通關係與 Cluster Points 的空間分群是不同概念。

## 官方文件連結

- [Connectivity SOP](https://www.sidefx.com/docs/houdini/nodes/sop/connectivity.html)

## 適用 Houdini 版本

官方線上 Houdini 22.0 文件，2026-12-16 核對；流程與範例尚未實測。
