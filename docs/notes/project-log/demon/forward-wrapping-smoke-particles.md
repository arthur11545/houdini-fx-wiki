---
title: 前射纏繞煙霧粒子
note_id: demon-forward-wrapping-smoke-particles
category: project-log
aliases: [前射粒子, 纏繞粒子]
tags: [Houdini, POP, 粒子, 煙霧, 曲線]
summary: 以曲線引導前射粒子，分出發光、漫反射與煙霧三層，再以 density 與曲線速度場驅動 Pyro。
created: 2026-12-20
updated: 2026-12-27
status: 依作者截圖記錄・官方節點已核對，完整流程待實測
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/resample.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/polyframe.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/trail.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/rest.html
  - https://www.sidefx.com/docs/houdini/nodes/dop/popsource.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/xyzdist.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/primuv.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/findattribval.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/worleynoise.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/rotate.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumerasterizeattributes.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumevelocity.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/volumetrail.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/pyrosolver.html
verified_on: 2026-12-25
documentation_version: Houdini 22.0 線上文件
tested_version: 作者截圖為 Houdini FX 21.0.440；本篇未重新執行 Houdini 實測
---

# 前射纏繞煙霧粒子

先用曲線固定前射路徑，再讓發射點沿線前進，留下連續粒子束。接著把粒子分束、向曲線收攏並繞軸旋轉，做出纏繞的發光與漫反射層。煙霧分支再沿用這組造型，將粒子密度與曲線速度轉成體積，交給 Pyro 產生流動與膨脹。

## 網路總覽

### 01｜曲線、基礎粒子與三組效果

![前射纏繞煙霧粒子的四視圖與整體節點分區](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-51-35.png)

網路分成 `CURVE`、`PRT BASE`、發光、漫反射與煙霧。曲線決定整體走向，基礎粒子提供共用來源，再分支處理不同的視覺層次。

## 建立前射引導曲線

### 02｜先確定前射路徑

![先建立由角色前方向外延伸的引導曲線](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-53-06.png)

先完成曲線的分布與彎曲輪廓，讓後續粒子有明確的移動路徑，也方便從鏡頭檢查各束效果的位置。

### 03｜建立起點與方向參考點

![Sphere、Clip、Scatter 建立前方起點，Add 提供角色後方參考點](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-55-16.png)

[Sphere](../../sop/sphere.md) 經 [Clip](../../sop/clip.md) 保留需要的區域，再用 [Scatter](../../sop/scatter.md) 產生角色前方的起點。[Add](../../sop/add.md) 在角色後方提供參考點，送進 [`set_n`](../../sop/attribute-vop.md) [Attribute VOP](../../sop/attribute-vop.md) 計算向外的方向。

### 04｜以位置差建立 N

![set_n 以起點位置減去參考位置，加入 Noise 後輸出 N](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-09.png)

[Import Point Attribute](../../vop/import-point-attribute.md) 讀取參考點的 `P`，用目前起點 `P` 減去它，再正規化並調整方向比例。加上 [Turbulent Noise](../../vop/turbulent-noise.md) 後寫入 `N`，讓線段向前展開且方向略有差異。

### 05｜保留每條曲線的識別碼

![set_curve_id 將起點編號存成整數 curveu_id](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-28.png)

[`set_curve_id`](../../sop/attribute-wrangle.md) [Attribute Wrangle](../../sop/attribute-wrangle.md) 在 SOP 的 Points 層級，以輸入起點的 `ptnum` 建立整數 Point 屬性 `curveu_id`。後續用它區分各條曲線，也讓粒子保留所屬曲線的對應關係。

### 06｜沿 N 複製線段

![Copy to Points 將 Line 複製到起點，形成向前展開的直線](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-44.png)

[Line](../../sop/line.md) 先沿局部 Z 軸建立，[Copy to Points](../../sop/copy-to-points.md) 再依起點的 `N` 定向，形成從角色前方向外展開的一組直線。

### 07｜重取樣並產生 curveu

![Resample 增加曲線取樣點並啟用 Curve U Attribute](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-56-59.png)

[Resample](../../sop/resample.md) 增加曲線上的取樣點，讓後面的變形有足夠細節；同時啟用 **Curve U Attribute**，產生沿線的 `curveu`，用來控制不同位置的效果強弱。

### 08｜讓各條曲線使用不同的 Noise

![set_noise 以 curveu_id 錯開 Curl Noise 的取樣位置](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_14-59-59.png)

[`set_noise`](../../sop/attribute-vop.md) 將 [Curl Noise](../../vop/curl-noise.md) 的位移加回 `P`，並用 `curveu_id` 改變 Offset。各條線因此有不同彎曲，避免整組一起出現相同的起伏。

### 09｜用 curveu 控制尾端擺動

![curveu 經 Ramp 控制 Curl Noise 振幅，讓曲線尾端擺動較強](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_15-01-19.png)

`curveu` 經 [Ramp](../../vop/ramp-parameter.md) 調整後控制 Noise 振幅，讓靠近起點的線段較穩定、尾端擺動較強。整體保留清楚的前射方向，再逐漸加入不規則變化。

### 10｜把曲線切線存成 N

![PolyFrame 將 Tangent Name 設為 N，輸出曲線局部方向](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_15-01-39.png)

[PolyFrame](../../sop/polyframe.md) 將 **Tangent Name** 設為 `N`，把變形後的局部切線寫入這個屬性，再由 [`Out_Curves`](../../sop/null.md) 輸出。這一階段的 `N` 是曲線方向，供後續纏繞旋轉作為局部軸。

## 讓發射點沿曲線前進

### 11｜建立前進的時間控制

![move_along_curve 的起訖時間、延遲與動畫 Ramp](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_15-15-15.png)

[`move_along_curve`](../../sop/attribute-vop.md) 用起訖時間與延遲控制發射點的前進進度，[Ramp](../../vop/ramp-parameter.md) 決定沿線移動的節奏。後面的粒子從這些移動位置持續產生，形成前射拖尾。

### 12｜分別讀入起點與曲線

![Object Merge 分別將 out_base_pt 與 Out_Curves 接入 move_along_curve](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_15-15-48.png)

兩個 [Object Merge](../../sop/object-merge.md) 分別讀入 [`out_base_pt`](../../sop/null.md) 和 [`Out_Curves`](../../sop/null.md)：第一輸入是要移動的起點，第二輸入是用來取樣位置的曲線。

### 13｜錯開各束的發射時機

![以 ptnum 產生延遲，XYZ Distance 找曲線，Primitive UV 讀取前進位置](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-37-33.png)

`ptnum` 經 [Random](../../vop/random.md) 產生不同延遲，再以 [Fit Range](../../vop/fit-range.md) 和 [Ramp](../../vop/ramp-parameter.md) 將時間轉成沿線進度。[XYZ Distance](../../vop/xyz-distance.md) 找到起點附近的曲線，[Primitive UV](../../vop/primitive-uv.md) 依進度讀取曲線上的 `P`，讓各束錯開時間向前移動。

### 14｜移除停止移動的發射點

![Trail 計算速度後，remove_stop_point 刪除速度長度為零的點](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-38-23.png)

[Trail](../../sop/trail.md) 由位置變化計算 `v`，接著 [`remove_stop_point`](../../sop/attribute-wrangle.md) 在 Points 層級刪除速度長度為零的點。這樣只保留正在前進的發射點，避免停在曲線端點持續堆積粒子。

### 15｜把單點擴成圓形發射截面

![圓形散點經 Rest 後複製到移動的引導點上](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-38-57.png)

[Circle](../../sop/circle.md) 經 [Scatter](../../sop/scatter.md) 產生圓形分布，再以 [Rest Position](../../sop/rest-position.md) 保存 `rest`。[Copy to Points](../../sop/copy-to-points.md) 將這組點複製到移動的引導點上，讓每束粒子具有截面寬度；`rest` 留給後續 Noise 使用。

### 16｜修正高速發射造成的斷點

![POP Source 使用 Back 和 Use Point Velocity 修正高速來源的粒子間隙](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-51-55.png)

來源移動太快時，逐幀發射會留下分離的圓環。[POP Source](../../pop/pop-source.md) 將 **Interpolate Source** 設為 **Back**、**Interpolation Method** 設為 **Use Point Velocity**，利用來源的 `v` 補出幀內發射位置；圖中對照顯示粒子束因此連續起來。

### 17｜保留後續造型需要的屬性

![Attribute Delete 保留 v、curveu_id、id、life、rest 與 age 後快取基礎粒子](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_16-52-25.png)

POP 之後用 [Attribute Delete](../../sop/attribute-delete.md) 的 **Delete Non Selected** 保留 `v`、`curveu_id`、`id`、`life`、`rest` 與 `age`，再快取為共用的 `prt_base`。這些屬性分別支援速度、曲線對應、粒子識別與後續形狀控制。

## 分束、收攏與纏繞

### 18｜從共用來源分出發光層

![發光分支同時讀入 prt_base 基礎粒子與 Out_Curves 引導曲線](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_21-01-16.png)

發光分支同時讀取 `prt_base` 與 [`Out_Curves`](../../sop/null.md)：粒子提供形狀素材，曲線提供收攏中心與旋轉軸。漫反射分支也沿用這組來源。

### 19｜用 rest Noise 切出細束

![set_noise3 以 rest 取樣 Flow Noise，並依遮罩刪除部分粒子](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_21-09-44.png)

[`set_noise3`](../../sop/attribute-vop.md) 以 `rest` 取樣 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，用 `curveu_id` 錯開每條曲線的 Noise。結果經 [Fit](../../vop/fit-range.md) 形成遮罩，再刪除低於門檻的點，將原本厚實的粒子束切出細條紋理。

### 20｜把曲線 ID 提升到 Primitive

![Attribute Promote 將曲線的 curveu_id 從 Point 提升到 Primitive](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_21-10-00.png)

曲線分支用 [Attribute Promote](../../sop/attribute-promote.md) 將 `curveu_id` 從 Point 提升成 Primitive 屬性，讓後面的查詢能以粒子的 ID 找到對應曲線 primitive。

### 21｜依年齡、分束與沿線位置控制收攏

![push1 依 curveu_id 查詢曲線，以 age、Worley Noise 與 curveu 控制位置混合](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_22-14-11.png)

[`push1`](../../sop/attribute-vop.md) 用 [Find Attribute Value](../../vop/find-attribute-value.md) 找到相同 `curveu_id` 的曲線編號，搭配 [XYZ Distance](../../vop/xyz-distance.md) 的參數位置，由 [Primitive UV](../../vop/primitive-uv.md) 讀取參考 `P`。多層 [Mix](../../vop/mix.md) 以 `age`、[Worley Noise](../../vop/worley-noise.md) 與 `curveu` 控制粒子向曲線靠攏的程度，形成粗細不均、前段集中而尾端較散的束狀分布。

### 22｜保存 Worley 的分束識別

![以 worley_seed 顯示粒子分束，供後續旋轉差異使用](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_22-14-37.png)

[Worley Noise](../../vop/worley-noise.md) 的 seed 輸出存為 `worley_seed`，保留各個細束的識別。圖中的顏色用來查看分束結果，後面再用這個值讓不同束產生不同的旋轉量。

### 23｜讓細束繞著曲線纏繞

![rot1 處理前後對照，平行粒子束變成繞曲線交錯的形狀](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-19_22-15-50.png)

[`rot1`](../../sop/attribute-vop.md) [Attribute VOP](../../sop/attribute-vop.md) 把收攏後的細束繞著曲線轉動，讓原本並排的條紋形成交錯纏繞。前後對照可看出同一條主曲線周圍出現不同旋轉相位的粒子束。

### 24｜在曲線局部座標中旋轉

![rot1 讀取曲線 P 和 N，旋轉相對位移後加回曲線位置](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-20_00-59-55.png)

先以粒子 `P` 減去取樣到的曲線 `P`，取得相對位移；再把曲線 `N` 正規化作為旋轉軸。`curveu`、`worley_seed` 與 `age` 共同控制角度，[Rotate](../../vop/rotate.md) 建立旋轉矩陣後作用在相對位移上，最後加回曲線 `P`，得到纏繞後的位置。

### 25｜設定發光粒子的顏色與輸出

![Color 設定橘色，Attribute Delete 保留 Cd 和 v，再輸出發光粒子](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-20_01-00-54.png)

[Color](../../sop/color.md) 設定橘色 `Cd`，[Attribute Delete](../../sop/attribute-delete.md) 保留 `Cd` 與 `v`，再輸出 `out_trail_prt_emis`。這裡完成的是發光分支的粒子資料與顏色整理。

## 漫反射粒子的差異處理

### 26｜共用原理，分開調整形狀

![發光和漫反射分支沿用 Noise、收攏及旋轉流程，以不同設定形成兩層粒子](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-20_01-04-53.png)

漫反射分支沿用 Noise 遮罩、向曲線收攏及繞軸旋轉的做法，再分別調整強度，形成與橘色發光細束不同的寬度和分布。兩組疊在一起，增加主束與外層之間的層次。

### 27｜隨 age 增加擾動，讓外層逐漸散開

![add_noise 以位置與時間取樣 Curl Noise，並以 age 控制振幅](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-20_01-07-43.png)

漫反射分支另外加入 [`add_noise`](../../sop/attribute-vop.md)：位置與時間組成 [Curl Noise](../../vop/curl-noise.md) 的取樣座標，`curveu_id` 錯開 Offset，`age` 控制振幅，再把結果加回 `P`。粒子越老，擾動越強，讓外層逐漸鬆散、向周圍擴開。

## 煙霧來源與粒子造型

### 28｜從同一組曲線分出煙霧

![煙霧分支由粒子造型與曲線速度兩路組成，再合併進 Pyro Solver](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-27-43.png)

煙霧分成兩路：左側把粒子整理成 `density`，右側從引導曲線建立速度場。兩者經 [Merge](../../sop/merge.md) 送進 [Pyro Solver](../../pyro/pyro-solver.md)，模擬後快取並輸出 `out_trail_volume`。

### 29｜另存點數較少的煙霧來源

![作者標註煙霧使用點數較少的 low 版粒子快取](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-29-11.png)

煙霧沿用基礎粒子的發射方式，但另外建立點數較少的來源，再用 [File Cache](../../sop/file-cache.md) 保存為 `prt_src_volume_low`。粒子在這裡主要提供煙霧來源的形狀，不必維持發光與漫反射層的粒子密度。

### 30｜沿用原本的引導曲線

![煙霧來源與 Out_Curves 引導曲線的對應關係](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-30-07.png)

煙霧的 [Object Merge](../../sop/object-merge.md) 仍讀取 [`Out_Curves`](../../sop/null.md)，讓低密度粒子保留相同的路徑參考。曲線一方面供粒子收攏與旋轉，另一方面分出去建立速度場。

### 31｜共用漫反射層的造型流程

![煙霧與漫反射分支共用 Noise、收攏、擾動及旋轉設定](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-36-28.png)

作者標註煙霧與漫反射分支使用相同的造型設定：先以 Noise 篩點，再向曲線收攏、加入擾動並繞線旋轉。煙霧因此延續粒子束的纏繞輪廓，之後才轉成體積。

### 32｜先在點上計算 density

[`Set_density`](../../sop/attribute-vop.md) 是 SOP 的 Point [Attribute VOP](../../sop/attribute-vop.md)。作者的內部截圖以 `age` 經 [Fit](../../vop/fit-range.md) 得到衰減，再將 `Cd` 的 X 分量經另一個 [Fit](../../vop/fit-range.md) 重映射，兩者相乘後寫出 float Point 屬性 `density`，並將結果送到 `Cd` 供檢視。低於門檻的點會被刪除，避免保留幾乎沒有密度的尾端。

### 33｜把粒子密度轉成體積

![Volume Rasterize Attributes 將 density 點屬性轉為煙霧來源體積](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-37-23.png)

[Volume Rasterize Attributes](../../sop/volume-rasterize-attributes.md) 的 **Attributes** 設為 `density`，把點上的密度轉為 VDB。圖中也開啟 **Velocity Blur**，沿粒子的速度路徑分布取樣，讓移動來源在體積中更連續。

## 用曲線建立煙霧速度場

### 34｜以曲線切線的反向建立 v

![set_v 在曲線點上以 N 的反向建立速度 v](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-37-34.png)

[`set_v`](../../sop/attribute-wrangle.md) [Attribute Wrangle](../../sop/attribute-wrangle.md) 位於 SOP，**Run Over = Points**，輸入是帶有 vector Point 屬性 `N` 的引導曲線；這個 `N` 是前面 [PolyFrame](../../sop/polyframe.md) 寫入的切線。作者使用以下程式建立 vector Point 屬性 `v`：

```vex
@v = -@N;
```

這裡取切線反向作為來源速度，供下一步轉為體積。

### 35｜將 v 轉成體積

![第二個 Volume Rasterize Attributes 將曲線點的 v 轉為速度體積](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-37-53.png)

另一個 [Volume Rasterize Attributes](../../sop/volume-rasterize-attributes.md) 將 **Attributes** 設為 `v`，把曲線點上的向量速度轉成 VDB。這一路提供運動方向，與左側控制煙量的 `density` 分開建立。

### 36｜在速度場上加入 [Curl Noise](../../vop/curl-noise.md)

![Volume Velocity 在曲線速度體積上加入隨時間變化的 Curl Noise](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-38-53.png)

[Volume Velocity](../../sop/volume-velocity.md) 開啟 **Add Curl Noise** 與 **Time Dependent**，在曲線速度上疊加隨時間變化的擾動，再以 `v_vel` 輸出。煙霧保留沿線流動的大方向，同時增加局部翻捲。

### 37｜用流線檢查速度場

![Volume Slice、Scatter 與 Volume Trail 顯示速度場中的流線](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-23_23-39-20.png)

從速度場取 [Volume Slice](../../sop/volume-slice.md)，在切片上 [Scatter](../../sop/scatter.md) 產生取樣點，再用 [Volume Trail](../../sop/volume-trail.md) 畫出流線，檢查流向與旋渦。這條分支用於檢視；真正送進 Pyro 的是 `density` 與 `v_vel` 兩路體積。

## 合併來源並進行 Pyro 模擬

### 38｜把 density 與 v 對應到模擬欄位

![Pyro Solver 的 Setup、Sourcing、Shape 與 Output 模擬設定總覽](../../../assets/images/demon-forward-wrapping-smoke-particles/Snipaste_2026-12-27_01-49-25.png)

[Merge](../../sop/merge.md) 後把 `density` 加入煙霧密度與 `divergence`，把曲線速度 `v` 加入 `vel`，讓煙霧沿曲線流動並膨脹。Shape 以 `density` 控制 Turbulence，增加局部翻捲。

最後輸出 `density`、`vel` 與 `Cd`，轉成 16-bit float VDB 後快取。
