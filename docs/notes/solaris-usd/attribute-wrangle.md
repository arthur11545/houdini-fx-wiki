---
title: Attribute Wrangle（LOP）
note_id: solaris-usd-attribute-wrangle
category: solaris-usd
node_type: lop/attribwrangle
aliases: []
tags:
- Houdini
- Demon
summary: 以 VEX 修改 USD prim 屬性與 primvars。
created: '2026-12-27'
updated: '2026-12-27'
status: 官方文件已核對・專案用法依截圖記錄，待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件
tested_version: 未重新執行 Houdini 實測；專案依作者截圖記錄
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/nodes/lop/attribwrangle.html
---

# Attribute Wrangle（LOP）

以 VEX 修改 USD prim 屬性與 primvars。

## 運作原理

依 Primitives 選取逐個 prim 執行程式；`@primpath` 是目前 prim 的路徑。一般情況操作 USD 物件，啟用 Run on Elements of Array Attributes 後可逐個陣列元素處理。與 [SOP Attribute Wrangle](../sop/attribute-wrangle.md) 的執行層級不同。

## 常用設定

- Primitives 先選準 USD prim。
- 修改粒子 widths 陣列時，使用 Run on Elements of Array Attributes。
- 屬性名稱、型別與 Bindings 要對應 USD 資料。

## Demon 專案中的用法

在 `/FX/volume/` 執行下列作者程式，建立 float 的 AOV 資料來源；執行對象為 prim，未開啟陣列元素模式。

```vex
f@primvars:smoke = 1.0;
```

另一個 `set_pscale` 選取 `/FX/prt/points_0` 並開啟陣列元素模式，對既有 float `widths` 的每個元素乘上自訂倍率；`pscale_adjust` 是作者建立的 float 控制參數。

```vex
@widths *= ch("pscale_adjust");
```

`smoke` 供 [Karma Render Settings](karma-render-settings.md) 的 Primvar AOV 讀取；不是直接改變體積 density。

![Demon 專案的 Attribute Wrangle（LOP） 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-43-29.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
