---
title: Random
note_id: vop-random
category: vop
node_type: vop/random
aliases: []
tags: [VOP, Demon]
summary: 根據輸入種子產生可重現的隨機值。
created: 2026-12-17
updated: 2026-12-17
status: 依截圖整理・待實測
houdini_version: 待確認
favorite: false
related: []
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/random.html
---

# Random

根據輸入種子產生可重現的隨機值。

## 怎麼用

將穩定 ID 接到 pos，再用 Fit Range 轉成需要的數值範圍。

## Demon 專案中的用法

Demon 以 `id_orig` 產生每條引導線的 `twist`，也用於每組煙霧內縮與外炸時的位移倍率。 [看製作截圖](../project-log/demon/surrounding-smoke.md)。

## 注意

同一 ID 會得到相同的隨機結果；若想讓每點都不同，種子也必須逐點不同。
