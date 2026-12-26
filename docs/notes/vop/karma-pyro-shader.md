---
title: Karma Pyro Shader
note_id: vop-karma-pyro-shader
category: vop
node_type: vop/kma_pyroshader
aliases: []
tags:
- Houdini
- Demon
summary: 透過體積場控制煙霧、散射與火焰的材質外觀。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/vop/kma_pyroshader.html
---

# Karma Pyro Shader

透過體積場控制煙霧、散射與火焰的材質外觀。

## 運作原理

以 Bindings 指定的體積場取樣，通常由 `density` 決定煙霧，再以材質控制吸收、散射和發光。這是渲染階段的外觀調整，不會重新模擬煙霧。

<div class="io-grid" markdown="1">
<div markdown="1">

## Input

- 此截圖以節點參數與 Bindings 取樣體積，沒有另接資料線。

</div>
<div markdown="1">

## Output

- `volume`：體積 shader，接到材質的 volume 端。
- `aov_scatter`、`aov_fire`：截圖可見的 AOV 輸出端，依材質網路需求使用。

</div>
</div>

## 常用設定

- Bindings 的 Density Volume 必須對上來源場名。
- Density Scale 控制材質中的煙霧密度倍率。
- Smoke Color、Shadow Density 調整外觀與陰影濃度。
- Anisotropy 控制散射方向偏好；Scatter／Fire 另控制發光成分。

![Demon 專案的 Karma Pyro Shader 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-20-08.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
