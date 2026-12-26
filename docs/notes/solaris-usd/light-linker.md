---
title: Light Linker
note_id: solaris-usd-light-linker
category: solaris-usd
node_type: lop/lightlinker
aliases: []
tags:
- Houdini
- Demon
summary: 指定燈光能照到哪些物件，獨立控制各層受光。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/lightlinker.html
---

# Light Linker

指定燈光能照到哪些物件，獨立控制各層受光。

## 運作原理

預設 USD 燈光照亮所有 prim；以規則的 Include／Exclude 清單限制照明對象。只在明確限制 Include 時，未包含的角色才不接收該燈直接照明；不代表它不受場景其他光源影響。

## 常用設定

- 左側選燈、右側選物件，中間建立照明規則。
- Include 加入受光對象，Exclude 排除對象。
- 規則左上角的勾選框控制啟用。
- Light Link 控制照明；Shadow Link 控制投影關係，支援範圍依渲染器而異。

## Demon 專案中的用法

只讓煙霧接收指定燈光，利用不受這些燈直接照明的角色遮住後方煙霧，取得帶有角色輪廓的簡易視覺遮罩。角色仍保留於場景；暗色輪廓不等同真正 Alpha 挖空。

![Demon 專案的 Light Linker 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_04-00-58.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
