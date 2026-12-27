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
- https://www.sidefx.com/docs/houdini/vex/functions/usd_addprimvar.html
- https://www.sidefx.com/docs/houdini/vex/functions/usd_setprimvar.html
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

`smoke_alpha` 的 Source Type 設為 Primvar、Source Name 填 `smoke`，對應 [Attribute Wrangle（LOP）](../../solaris-usd/attribute-wrangle.md) 的 `primvars:smoke`。這是自訂資料通道，仍需檢查實際輸出是否符合需要的煙霧半透明遮罩。

![把 smoke 資料連到遮罩 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-17-40.png)

## 22｜調整取樣分配並保留其餘分量

作者在發光場景採用 Uniform，讓每個像素使用相同取樣數，並保留漫反射、反射、Visible Lights、Combined Volume 等需要的分量。Uniform 不是保證更均勻照明的開關；是否改善雜訊，要依實際 AOV 比較。

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-19-05.png)

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-19-40.png)

![調整取樣分配並保留其餘分量](../../../assets/images/demon-solaris/Snipaste_2026-12-27_04-20-02.png)

## 前射纏繞效果的分層

沿用前面的場景，這次把前射纏繞效果拆成煙霧、發光粒子與漫反射粒子，分別控制外觀，再輸出照明與識別通道。

## 23｜關閉 FX 分支的地面發光

以 [Edit Properties](../../solaris-usd/edit-properties.md) 的 [`edit_mtlxmultiply2`](../../solaris-usd/edit-properties.md) 覆寫地面材質乘法節點的 `inputs:in2` 為 `0`。地面仍保留在場景中，但不讓原本的地面發光混入這次 FX 分層。

![前射纏繞效果關閉地面發光倍率](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-27-45.png)

## 24｜匯入前射纏繞煙霧

[SOP Import](../../solaris-usd/sop-import.md) 的 [`FX_volume1`](../../solaris-usd/sop-import.md) 讀取 `out_trail_volume`，匯入 `/FX/volume`；接著用 [Material Library](../../solaris-usd/material-library.md) 綁定 `FX_smoke`，讓幾何來源與煙霧材質各自管理。

![前射纏繞煙霧匯入與材質分支](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-28-42.png)

## 25｜設定煙霧的散射與陰影

[Karma Pyro Shader](../../vop/karma-pyro-shader.md) 讀取煙霧密度，透過 Density Scale 與 Shadow Density 控制濃淡和遮光程度。這裡的「體積」就是煙霧；體積散射是光在煙霧內改變方向，部分光進入鏡頭，形成被照亮的煙霧外觀。

![前射纏繞煙霧的 Karma Pyro Shader](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-29-33.png)

## 26｜建立 smoke 識別並確認寫入位置

在 LOP [Attribute Wrangle](../../solaris-usd/attribute-wrangle.md) 的 [`set_primvar1`](../../solaris-usd/attribute-wrangle.md) 選取 `/FX/volume/`，關閉 Run on Elements of Array Attributes，對選取的 prim 執行作者提供的程式：

```vex
usd_addprimvar(0, s@primpath, "smoke", "float");
usd_setprimvar(0, s@primpath, "smoke", 1);
```

第一行建立 float primvar，第二行設成 `1`。`0` 指目前節點的 stage，`s@primpath` 是目前 prim 路徑；這組函式的名稱填 `smoke`，不用加 `primvars:`。

查看時，先將顯示節點設在這個節點或其下游，再於 Scene Graph Tree 選取 **`/FX/volume`**，到 Scene Graph Details 找 **`primvars:smoke = 1.0`**。截圖寫在這個父層，應在這裡檢查，與材質內的 Smoke 參數不同。

![Scene Graph Details 顯示煙霧父層的 primvars smoke 值為一](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-31-19.png)

## 27｜獨立匯入發光粒子

[SOP Import](../../solaris-usd/sop-import.md) 的 [`FX_prt1`](../../solaris-usd/sop-import.md) 讀取 `out_trail_prt_emis`，放到 `/FX/prt_emission`。[Material Library](../../solaris-usd/material-library.md) 將 `prt_emission` 材質指派給這個階層，保留獨立的發光分支。

![前射纏繞發光粒子的匯入與材質指定](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-32-59.png)

## 28｜沿用來源粒子顏色發光

[USD Prim Var Reader](../../vop/usd-prim-var-reader.md) 以 Float 3 讀取 `displayColor`，接到 [MtlX Standard Surface](../../vop/mtlx-standard-surface.md) 的 Emission Color。關閉 Base、Specular，讓材質以來源顏色自發光，亮度再由 Emission 控制。

![來源 displayColor 接到粒子材質的發光顏色](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-34-01.png)

## 29｜調整發光粒子寬度

LOP [Attribute Wrangle](../../solaris-usd/attribute-wrangle.md) 的 [`set_pscale1`](../../solaris-usd/attribute-wrangle.md) 選取 `/FX/prt_emission/points_0`，開啟 Run on Elements of Array Attributes，逐個縮放既有 float `widths` 陣列。`pscale_adjust` 是作者建立的 float 控制參數。

```vex
@widths *= ch("pscale_adjust");
```

![在 USD Points 上調整發光粒子 widths](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-34-22.png)

## 30｜標記發光來源與照明取樣

[Render Geometry Settings](../../solaris-usd/render-geometry-settings.md) 選取 `/FX/prt_emission`，設定 `LPE Tag = particles`，讓照明 AOV 可以辨認這組發光來源；Efficient Emissive Sampling 設為 Yes，讓 Karma 對它進行光源取樣。是否自發光仍由材質 Emission 決定。

![發光粒子的 LPE Tag 與 Efficient Emissive Sampling](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-34-58.png)

## 31｜另建漫反射粒子分支

[SOP Import](../../solaris-usd/sop-import.md) 的 [`particle_diffuse`](../../solaris-usd/sop-import.md) 讀取 `out_trail_prt_diffuse`，放到 `/FX/prt_diffuse`，再以 [Material Library](../../solaris-usd/material-library.md) 綁定 `prt_diffuse`。這條分支與發光粒子分開，因此可以各自控制材質、尺寸與識別值。

![前射纏繞漫反射粒子的獨立分支](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-35-59.png)

## 32｜獨立控制漫反射粒子尺寸

LOP [Attribute Wrangle](../../solaris-usd/attribute-wrangle.md) 的 [`set_pscale2`](../../solaris-usd/attribute-wrangle.md) 選取 `/FX/prt_diffuse/points_0`，開啟陣列元素模式，同樣用 `@widths *= ch("pscale_adjust");` 調整 float 寬度陣列。這個倍率只影響漫反射粒子分支。

![漫反射粒子的獨立 widths 倍率](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-36-09.png)

## 33｜替漫反射粒子寫入 diffuse 識別

LOP [Attribute Wrangle](../../solaris-usd/attribute-wrangle.md) 的 [`set_primvar2`](../../solaris-usd/attribute-wrangle.md) 選取 `/FX/prt_diffuse`，關閉陣列元素模式，建立另一個 float 識別值：

```vex
usd_addprimvar(0, s@primpath, "diffuse", "float");
usd_setprimvar(0, s@primpath, "diffuse", 1);
```

在 Scene Graph Tree 選取 **`/FX/prt_diffuse`**，Scene Graph Details 可看到 **`primvars:diffuse = 1.0`**。這個值供 `prt_diffuse_alpha` 讀取，與後面名為 `diffuse_particles` 的照明 AOV 用途不同。

![漫反射粒子父層的 primvars diffuse 值為一](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-36-19.png)

## 34｜指定煙霧與漫反射粒子的受光關係

[Light Linker](../../solaris-usd/light-linker.md) 的 [`lightlinker2`](../../solaris-usd/light-linker.md) 將 `/FX/volume` 與 `/FX/prt_diffuse` 納入指定燈光的受光規則，讓兩條分支接收照明。角色仍在場景中保留遮擋；排除角色的受光可利用明暗差異製作簡易遮罩，但不會自動把角色的 Alpha 挖空。

![指定燈光照亮煙霧與漫反射粒子](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-41-46.png)

## 35｜輸出兩種照明與兩種識別 AOV

[Karma Render Settings](../../solaris-usd/karma-render-settings.md) 的 [`Demon_char_fx_02`](../../solaris-usd/karma-render-settings.md) 建立四個自訂通道，將照明貢獻與自訂識別資料分開調整。

| Name | Source Type | Source Name | 用途 |
| --- | --- | --- | --- |
| `volume_particles` | LPE | `CV.*<L.'particles'>` | 粒子發光來源照亮煙霧的貢獻 |
| `smoke_alpha` | Primvar | `smoke` | 讀取煙霧的 `primvars:smoke` |
| `diffuse_particles` | LPE | `C<RD>.*<L.'particles'>` | 粒子發光來源照在物體表面的漫反射貢獻 |
| `prt_diffuse_alpha` | Primvar | `diffuse` | 讀取漫反射粒子的 `primvars:diffuse` |

![前射纏繞效果的煙霧照明與 smoke 識別通道](../../../assets/images/demon-solaris/Snipaste_2026-12-27_16-54-07.png)

兩個 LPE 都從攝影機 `C` 開始，差別是第一個散射事件：`V` 是煙霧內的體積散射；`<RD>` 是同一次表面漫反射事件，`R` 表示表面反射、`D` 指定漫反射。後面的 `.*` 允許零次或多次事件，最後以 `<L.'particles'>` 篩選標記為 `particles` 的光源。

因此 `diffuse_particles` 可以包含角色、地面或其他受光物體上的漫反射，實際範圍由材質、遮擋與受光規則決定；它不會因名稱相近就只選 `/FX/prt_diffuse`。這兩個照明通道也不是直接看見的粒子自發光顏色。

兩個 Primvar 通道則讀取前面寫入的識別值。`_alpha` 是作者的命名，實際是否符合需要的半透明遮罩仍須檢查渲染結果。

![粒子光源的表面漫反射 AOV 與漫反射粒子識別 AOV](../../../assets/images/demon-solaris/Snipaste_2026-12-27_22-29-40.png)

## 預覽紀錄

部分原始截圖仍顯示 OptiX fail／critical error。這些畫面用於記錄節點設定，不代表渲染已完成或錯誤已解決。
