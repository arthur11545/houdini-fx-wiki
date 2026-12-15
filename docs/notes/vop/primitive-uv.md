---
title: Primitive UV
note_id: vop-primitive-uv
category: vop
node_type: vop/primuv
aliases: [Primitive Attribute, primuv, 表面屬性採樣]
tags: [VOP, VEX, 插值, 屬性]
summary: 使用 primitive 編號與參數座標讀取表面屬性。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・範例待實測
houdini_version: '官方線上文件 22.0；實測版本待確認'
verified_on: 2026-12-16
favorite: true
related: [vop-xyz-distance]
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/primuv.html
  - https://www.sidefx.com/docs/houdini/vex/functions/primuv.html
---

# Primitive UV

## 節點名稱

筆記保留常用稱呼 **Primitive UV**。官方目前的 VOP 名稱是 **Primitive Attribute**，operator 為 `primuv`，對應 VEX `primuv()`。

## 簡單理解

給它「第幾個 primitive」和「primitive 內的位置」，就能讀取那裡的 `P`、`Cd` 等屬性。

## 運作原理

`primuv()` 使用 primitive 固有的參數座標。讀取 point 或 vertex 屬性時，會依所在位置插值；這不是透過貼圖用的 `uv` 屬性查詢。若要以 `uv` 屬性採樣，應參考 `uvsample()`。[官方說明](https://www.sidefx.com/docs/houdini/vex/functions/primuv.html)

## Input / Output

| Input | 用途 |
| --- | --- |
| geometry | 被採樣的幾何 |
| attribute_name | 例如 `P` 或 `Cd` |
| prim_num | primitive 編號 |
| uvw | 該 primitive 內的參數位置 |

Output 為指定型別的屬性值。不存在的 primitive 或屬性會回傳 `0`，不能單靠零值判斷查詢成功。

## 常用節點搭配

先由 XYZ Distance 取得 `prim` 與 `uvw`，再用 Primitive Attribute 取值。

## 實際應用

讓點貼到 polygon 表面，或讀取目標表面顏色。若要跨影格保持對應，必須先評估拓樸是否穩定；每幀重找最近點與保存原本的 primitive/uvw 是不同策略。

## VEX 對應寫法

Point Wrangle，第二個輸入接目標表面：

```vex
int prim = -1;
vector uvw = {0, 0, 0};
xyzdist(1, @P, prim, uvw);
if (prim >= 0) {
    @P = primuv(1, "P", prim, uvw);
}
```

## 注意事項

- `uvw` 必須與同一份幾何及 primitive 對應。
- 拓樸或 primitive 編號改變後，舊的對應可能失效。
- 這裡的 UV 不要求物件先做 UV Unwrap。

## 官方文件連結

- [Primitive Attribute VOP](https://www.sidefx.com/docs/houdini/nodes/vop/primuv.html)
- [primuv VEX](https://www.sidefx.com/docs/houdini/vex/functions/primuv.html)

## 適用 Houdini 版本

依官方線上 Houdini 22.0 文件，2026-12-16 核對；VOP 文件標示自 13.0 提供。程式碼實測與其他版本介面待確認。
