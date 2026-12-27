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
- https://www.sidefx.com/docs/houdini/vex/functions/usd_addprimvar.html
- https://www.sidefx.com/docs/houdini/vex/functions/usd_setprimvar.html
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

## 用 USD 函式明確建立 primvar

前射纏繞分支改用作者提供的兩行寫法。環境仍為 LOP，Primitives 選取 `/FX/volume/`，對 prim 執行，關閉 Run on Elements of Array Attributes：

```vex
usd_addprimvar(0, s@primpath, "smoke", "float");
usd_setprimvar(0, s@primpath, "smoke", 1);
```

`usd_addprimvar` 建立指定型別，`usd_setprimvar` 寫入值；`0` 是目前 stage，`s@primpath` 是目前 prim 路徑。這組函式的 primvar 名稱不加 `primvars:` 前綴。

漫反射粒子分支則選 `/FX/prt_diffuse`，將兩行的名稱改為 `diffuse`，建立 float 的 `primvars:diffuse = 1`。

## 到哪裡確認寫入結果

顯示節點設在本節點或下游，在 Scene Graph Tree 選取實際寫入的 prim，再到 Scene Graph Details 找屬性：

- `/FX/volume`：`primvars:smoke = 1.0`。
- `/FX/prt_diffuse`：`primvars:diffuse = 1.0`。

截圖是在這兩個父層寫入；若選到材質 shader，看到的是材質的 `inputs:*`，不會是這裡的識別值。它們供 [Karma Render Settings](karma-render-settings.md) 的 Primvar AOV 使用。

![在煙霧父層確認 primvars smoke](../../assets/images/demon-solaris/Snipaste_2026-12-27_16-31-19.png)

![Demon 專案的 Attribute Wrangle（LOP） 設定](../../assets/images/demon-solaris/Snipaste_2026-12-27_03-43-29.png)

[查看 Demon Solaris 製作流程](../project-log/demon/solaris.md)。
