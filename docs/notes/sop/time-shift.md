---
title: TimeShift
note_id: sop-time-shift
category: sop
aliases: []
tags:
- Houdini
summary: 在指定的其他時間求值上游幾何，可取得某個固定影格。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/timeshift.html
node_type: sop/timeshift
---

# TimeShift

## 運作原理

在指定的其他時間求值上游幾何，可取得某個固定影格；它本身不保存磁碟快取。

## 常用設定與使用重點

Frame／Time 決定來源時間；Integer Frame 決定是否取整。固定 Frame 可保存靜止參考狀態；改動來源仍可能重新 cook。
