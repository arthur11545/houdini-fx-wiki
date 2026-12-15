---
title: XYZ Distance
note_id: vop-xyz-distance
category: vop
node_type: vop/xyzdist
aliases: [xyzdist, 最近表面距離]
tags: [VOP, VEX, 最近點, 表面採樣]
summary: 找到表面最近位置，取得距離、primitive 編號與參數座標。
created: 2026-12-16
updated: 2026-12-16
status: 官方文件已核對・範例待實測
houdini_version: '官方線上文件 22.0；實測版本待確認'
verified_on: 2026-12-16
favorite: true
related: [vop-primitive-uv, vop-pc-open]
sources:
  - https://www.sidefx.com/docs/houdini/nodes/vop/xyzdist.html
  - https://www.sidefx.com/docs/houdini/vex/functions/xyzdist.html
---

# XYZ Distance

## 節點名稱

**XYZ Distance** · VOP `xyzdist` · VEX `xyzdist()`。

## 簡單理解

拿一個空間位置詢問幾何：「你的表面上，哪個位置離我最近？」結果可以落在 polygon 內部，不一定是現有 point。

## 運作原理

查找最近的 primitive，同時回傳該 primitive 內的參數座標。接著以 `primuv()` 讀取該位置的 `P` 或其他屬性。`xyzdist()` 本身不移動點。[官方說明](https://www.sidefx.com/docs/houdini/vex/functions/xyzdist.html)

## Input / Output

| 項目 | 說明 |
| --- | --- |
| Input Geometry | 被查詢的幾何；VOP 可使用檔案或 `op:` 路徑 |
| Position | 查詢位置，應與目標幾何處於相同座標空間 |
| Distance | 到最近表面位置的距離 |
| Primitive | 最近 primitive 編號；找不到時為 `-1` |
| Primitive UV | primitive 的參數座標，並非貼圖 `uv` 屬性 |

## 參數說明

- **Primitive Group**：限制查詢範圍；空白代表全部。
- **Max Search Distance**：限制搜尋距離，可能提早結束搜尋。

## 常用節點搭配

`XYZ Distance → Primitive Attribute → Bind Export`，或在 Attribute Wrangle 使用下方寫法。

## 實際應用

建立表面距離遮罩，或把散布點貼到另一份幾何上。練習時先用 polygon Grid 當目標，將少量點放在上方，觀察 `surface_dist`。

## VEX 對應寫法

Point Wrangle：第一個輸入是待查詢點，第二個輸入是 polygon 表面。VEX 輸入編號從 `0` 起算。

```vex
int prim = -1;
vector uvw = {0, 0, 0};
float d = xyzdist(1, @P, prim, uvw);
i@hitprim = prim;
v@hituvw = uvw;
if (prim >= 0) {
    f@surface_dist = d;
    v@closestP = primuv(1, "P", prim, uvw);
}
```

## 效果圖片

![XYZ Distance 與 Primitive UV 的資料流示意；不是 Houdini 截圖](../../assets/images/xyz-distance/flow.svg)

## 注意事項

- 先檢查 `prim >= 0` 再讀取屬性。
- Packed primitive 或具有非等比縮放的 sphere/tube/circle primitive，有官方註明的距離計算限制；正式使用前用實際資料驗證。
- `closestP` 只是儲存位置；需要貼附時才另行指定給 `@P`。

## 官方文件連結

- [XYZ Distance VOP](https://www.sidefx.com/docs/houdini/nodes/vop/xyzdist.html)
- [xyzdist VEX](https://www.sidefx.com/docs/houdini/vex/functions/xyzdist.html)

## 適用 Houdini 版本

核對日期：2026-12-16。依官方線上 Houdini 22.0 文件；VOP 文件標示自 12.5 提供。範例尚未在 Houdini 執行，其他版本介面待確認。
