---
title: Volume VOP
note_id: sop-volume-vop
category: sop
aliases: []
tags:
- Houdini
summary: 以內部 VOP 網路對體積的體素執行 CVEX，依場名綁定並讀寫數值。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 本篇未重新執行 Houdini 實測
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/sop/volumevop.html
node_type: sop/volumevop
---

# Volume VOP

## 運作原理

以內部 VOP 網路對體積的體素執行 CVEX，依場名綁定並讀寫數值；執行對象是體素，不是粒子點。

## 常用設定與使用重點

檢查體積 name 與輸出綁定名稱。Demon 的 vel_field 取 SDF 梯度、正規化並反向，寫入 vel。Volume VOP 是 SOP 外層容器，VOP 端口介紹則屬於內部節點。
