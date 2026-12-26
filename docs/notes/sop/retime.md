---
title: Retime
note_id: sop-retime
category: sop
aliases: []
tags:
- Houdini
summary: 把輸出時間映射到來源時間，並可在來源影格間插值，改變既有動畫或模擬的播放節奏。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/retime.html
node_type: sop/retime
---

# Retime

## 運作原理

把輸出時間映射到來源時間，並可在來源影格間插值，改變既有動畫或模擬的播放節奏。

## 常用設定與使用重點

Evaluation Mode 可按幀、時間或速度重定時；粒子數會變動時需檢查 ID 對應與插值設定。Demon 在粒子跟隨角色變形前調整時間。
