---
title: File Cache
note_id: sop-file-cache
category: sop
node_type: sop/filecache
aliases: []
tags:
- Houdini
- Demon
summary: 將幾何或模擬結果寫到磁碟，再直接讀回。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；截圖節點的精確資產版本待確認
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/filecache.html
---

# File Cache

**Context／Operator：** `sop/filecache`

將幾何或模擬結果寫到磁碟，再直接讀回。

## 運作原理

先 Save to Disk，再開啟 Load from Disk 讀取已保存結果，讓後續造型與算圖不用反覆計算上游。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 1：要儲存的幾何或體積。

</div>
<div markdown="1">

## Output

- 上游幾何，或已從磁碟載入的快取幾何，依模式而定。

</div>
</div>

## 使用重點

- Time Dependent Cache 決定單檔或逐幀快取。
- Simulation 決定是否依模擬需求順序計算。
- Load from Disk 切換讀取已保存的檔案。

## Demon 專案中的用法

基礎粒子、低密度煙霧來源與模擬煙霧分開快取，方便後續反覆調整。

[查看製作流程](../project-log/demon/forward-wrapping-smoke-particles.md)。

![Demon 專案中 File Cache 的節點或設定畫面](../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-29-11.png)

## 注意事項

上游設定改動後，舊快取不會自動代表新結果；需確認版本、幀範圍並重新保存。
