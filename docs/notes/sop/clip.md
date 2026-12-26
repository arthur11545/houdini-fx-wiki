---
title: Clip
note_id: sop-clip
category: sop
node_type: sop/clip
aliases: []
tags:
- Houdini
- Demon
summary: 用平面裁切幾何，保留指定一側的範圍。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/clip.html
---

# Clip

**Context／Operator：** `sop/clip`

用平面裁切幾何，保留指定一側的範圍。

## 運作原理

以平面位置和方向判定幾何位於哪一側，再依 Keep 設定裁切或保留。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要裁切的幾何。

</div>
<div markdown="1">

## Output

- 裁切、分組或折線處理後的幾何，依模式而定。

</div>
</div>

## 使用重點

- Origin 與 Direction 定義裁切平面。
- Keep 決定保留平面哪一側或全部幾何。

## Demon 專案中的用法

裁掉球面不需要的部分，只在保留下來的前方區域 [Scatter](scatter.md)，建立前射曲線起點。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 Clip 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-55-16.png)

## 注意事項

裁切不是自動封口；若下游需要封閉體積，還須檢查切口。
