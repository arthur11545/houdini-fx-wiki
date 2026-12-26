---
title: Solaris 分層算圖與 AOV
note_id: demon-solaris
category: project-log
aliases: []
tags:
- Houdini
- Demon
- Solaris
- AOV
summary: 組合場景、分離地面與角色，設定煙霧粒子材質、受光關係與合成 AOV。
created: '2026-12-27'
updated: '2026-12-27'
status: 依作者截圖整理・技術文件已核對・待實測
verified_on: '2026-12-27'
documentation_version: Houdini 22.0 線上文件；作者截圖版本待確認
tested_version: 未重新執行 Houdini 算圖
favorite: false
sources:
- https://www.sidefx.com/docs/houdini/render/lpe.html
- https://www.sidefx.com/docs/houdini/nodes/lop/karmarendersettings.html
- https://www.sidefx.com/docs/houdini/nodes/lop/lightlinker.html
---

# Solaris 分層算圖與 AOV

先組合場景，再拆出地面、角色與 FX 分支；煙霧和粒子各自設定材質，最後輸出供合成使用的照明與遮罩通道。

## 01｜組合場景與基礎照明

以 [SubLayer](../../solaris-usd/sublayer.md) 組合攝影機、地面和角色。接上 [Karma Physical Sky](../../solaris-usd/karma-physical-sky.md) 作為側向照明，再用 [Dome Light](../../solaris-usd/dome-light.md) 提供 HDRI 環境光。

![組合場景與基礎照明](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-22-04.png)

## 02｜拆出地面分支

用 [Prune](../../solaris-usd/prune.md) 將 `/char` 設為 Deactivate，在這條分支排除角色，留下地面獨立算圖。

![拆出地面分支](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-24-19.png)

## 03｜找到材質中需要覆寫的值

在 Scene Graph Details 找到地面材質乘法節點的 `inputs:in2`，右鍵選 Edit Property，建立 [Edit Properties](../../solaris-usd/edit-properties.md)。只覆寫這個倍率，就能調整地面發光而保留原材質結構。

![找到材質中需要覆寫的值](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-30-06.png)

![找到材質中需要覆寫的值](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-30-49.png)

## 04｜設定地面算圖與主要 AOV

以 [Karma Render Settings](../../solaris-usd/karma-render-settings.md) 設定攝影機與 EXR 輸出，選擇合成需要的漫反射、反射和發光分量；開啟 Split per LPE Tag 時可按標籤拆分。

![設定地面算圖與主要 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-37-51.png)

![設定地面算圖與主要 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-37-52.png)

## 05｜輸出合成用資料通道

另外保留 AO、世界座標 P、攝影機深度、UV 與幾何法線 Ng，供後期依位置或方向處理影像。這些資料各有用途，不需要全部當成一般色彩調整。

![輸出合成用資料通道](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-38-10.png)

## 06｜建立平滑深度通道

額外新增 `depth_smooth`，Source Type 使用 Raw，Source Name 為 `ray:hitPz`，Pixel Filter 使用 `ubox`。它會平均像素內樣本，輪廓邊緣可能混合前後景深度；依合成用途選用。

![建立平滑深度通道](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-38-44.png)

## 07｜只替指定 AOV 降噪

選擇 NVIDIA OptiX Denoiser，搭配 Albedo、N 輔助資訊，並在 AOVs 中指定需要處理的通道。保留資料通道原本的意義，不把所有 AOV 一律降噪。

![只替指定 AOV 降噪](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-41-04.png)

## 08｜拆出角色分支

另一條分支用 [Prune](../../solaris-usd/prune.md) 停用 `/ENV`，獨立輸出角色。保留平滑深度，並啟用以 `__materialname` 為來源的 CryptoMaterial，讓合成可按材質選取區域。

![拆出角色分支](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-54-15.png)

![拆出角色分支](../../../assets/images/demon-solaris/Snipaste_2026-12-27_02-55-29.png)

## 09｜準備 FX 分支的場景

FX 分支保留角色與地面作為遮擋環境，另用 [Edit Properties](../../solaris-usd/edit-properties.md) 把地面材質的發光倍率歸零，避免地面發光混入這一層。

![準備 FX 分支的場景](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-07-37.png)

## 10｜匯入煙霧並指定材質

以 [SOP Import](../../solaris-usd/sop-import.md) 讀取煙霧輸出，放在 `/FX/volume`。再用 [Material Library](../../solaris-usd/material-library.md) 建立 `FX_smoke`，並把 Geometry Path 指向煙霧階層。

![匯入煙霧並指定材質](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-12-06.png)

![匯入煙霧並指定材質](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-19-41.png)

## 11｜控制煙霧材質外觀

在材質中使用 [Karma Pyro Shader](../../vop/karma-pyro-shader.md)，由 density 場形成煙霧，以 Density Scale、Smoke Color 與 Shadow Density 控制濃淡和陰影。

![控制煙霧材質外觀](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-20-08.png)

## 12｜寫入煙霧 AOV 識別值

[Attribute Wrangle（LOP）](../../solaris-usd/attribute-wrangle.md) 選取煙霧 prim，寫入 float 的 `primvars:smoke = 1`，供後面的自訂 AOV 讀取；它本身不改煙霧密度。

執行環境為 LOP [Attribute Wrangle](../../solaris-usd/attribute-wrangle.md)，對選取的煙霧 prim 執行，未啟用陣列元素模式。

```vex
f@primvars:smoke = 1.0;
```

![寫入煙霧 AOV 識別值](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-43-29.png)

## 13｜匯入角色粒子並綁定材質

另一個 [SOP Import](../../solaris-usd/sop-import.md) 讀取角色粒子，放在 `/FX/prt`。[Material Library](../../solaris-usd/material-library.md) 將 `prt_emission` 綁到這個階層，與煙霧材質分開管理。

![匯入角色粒子並綁定材質](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-43-59.png)

![匯入角色粒子並綁定材質](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-44-10.png)

## 14｜用粒子顏色驅動自發光

[USD Prim Var Reader](../../vop/usd-prim-var-reader.md) 以 Float 3 讀取 `displayColor`，接到 [MtlX Standard Surface](../../vop/mtlx-standard-surface.md) 的 Emission Color。關閉 Base、Specular，讓粒子的外觀以自發光為主。

![用粒子顏色驅動自發光](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-45-04.png)

## 15｜在 USD 層調整粒子尺寸

[`set_pscale`](../../solaris-usd/attribute-wrangle.md) 選取 Points prim 並開啟 Run on Elements of Array Attributes，逐個修改 `widths`。這裡操作的是 USD 粒子寬度，不是直接修改 SOP 的 `pscale`。

既有 `widths` 為 float 陣列；`pscale_adjust` 是作者建立的 float 控制參數。

```vex
@widths *= ch("pscale_adjust");
```

![在 USD 層調整粒子尺寸](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-45-23.png)

## 16｜替粒子加上 LPE 標籤

用 [Render Geometry Settings](../../solaris-usd/render-geometry-settings.md) 選取 `/FX/prt`，指定 `LPE Tag = particles`，讓後面的光路篩選可辨識這組粒子。

![替粒子加上 LPE 標籤](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-51-03.png)

## 17｜提高發光粒子的取樣效率

開啟 Efficient Emissive Sampling，讓 Karma 把發光粒子作為光源取樣。材質 Emission 決定是否發光；這個選項控制的是照明取樣方式，改 No 不會直接關掉自發光。

![提高發光粒子的取樣效率](../../../assets/images/demon-solaris/Snipaste_2026-12-27_03-51-04.png)

## 18｜利用受光關係保留角色遮擋

先以 [Merge（LOP）](../../solaris-usd/merge.md) 組合場景、煙霧與粒子，再用 [Light Linker](../../solaris-usd/light-linker.md) 限制指定燈光的受光對象，讓煙霧接收照明，角色則保留遮擋。這是作者用受光差異製作簡易煙霧遮罩的方式；角色變暗不等同 Alpha 自動挖空。

![利用受光關係保留角色遮擋](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-00-58.png)

## 19｜建立 FX 的兩個自訂 AOV

`volume_particles` 使用 LPE，分離粒子對煙霧的照明；`smoke_alpha` 使用 Primvar，讀取前面寫入的 `smoke`。AOV 的 Name 是輸出名稱，Source Name 才是來源或篩選條件。

![建立 FX 的兩個自訂 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-05-15.png)

## 20｜分離粒子照亮煙霧的貢獻

LPE 使用 `CV.*<L.'particles'>`：`C` 是攝影機、`V` 是體積散射、`.*` 允許後續零次或多次事件，最後連到標記為 `particles` 的光源。獨立輸出這份照明，方便合成調整亮度與顏色；`CV` 不是 Combine Volume 的縮寫。

![分離粒子照亮煙霧的貢獻](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-15-45.png)

## 21｜把 smoke 資料連到遮罩 AOV

`smoke_alpha` 的 Source Type 設為 Primvar、Source Name 填 `smoke`，對應 Wrangle 的 `primvars:smoke`。這是自訂資料通道，仍需檢查實際輸出是否符合需要的煙霧半透明遮罩。

![把 smoke 資料連到遮罩 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-17-40.png)

## 22｜調整取樣分配並保留其餘分量

作者在發光場景採用 Uniform，讓每個像素使用相同取樣數，並保留漫反射、反射、Visible Lights、Combined Volume 等需要的分量。Uniform 不是保證更均勻照明的開關；是否改善雜訊，要依實際 AOV 比較。

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-19-05.png)

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-19-40.png)

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-20-02.png)

## 預覽紀錄

部分原始截圖仍顯示 OptiX fail／critical error。這些畫面用於記錄節點設定，不代表渲染已完成或錯誤已解決。
