---
title: 角色環繞粒子
note_id: demon-character-orbiting-particles
category: project-log
aliases: []
tags: [Houdini, POP, 粒子]
summary: 從角色表面建立引導曲線，再以曲線方向、環繞力與 Noise 驅動粒子。
created: 2026-12-18
updated: 2026-12-18
status: 依截圖整理，細節待實測
favorite: false
sources:
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbfrompolygons.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/convertvdb.html
  - https://www.sidefx.com/docs/houdini/nodes/vop/volumegradient.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/findshortestpath.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/vdbadvectpoints.html
  - https://www.sidefx.com/docs/houdini/nodes/sop/trail.html
verified_on: 2026-12-18
---

# 角色環繞粒子

從角色表面做出貼身曲線，選取四肢作為發射區，再用 POP 讓粒子沿角色流動、繞著曲線旋轉。以下依這批截圖的順序整理；畫面沒有顯示的參數與模擬結果不推測。

## 網路總覽

### 01｜五段製作線

![角色放大、中心線、環繞粒子及煙霧驅動的 SOP 網路總覽](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-30-42.png)

網路由左至右標成「角色放大」「角色中心線」「角色環繞粒子」「利用粒子環繞煙霧」「利用環繞煙霧驅動粒子」。這篇聚焦**角色中心線與環繞粒子**，最後一段的煙霧製作可接著看 [周圍環繞煙霧](surrounding-smoke.md)。

## 建立貼身的引導曲線

### 02｜整理角色比例

![角色網格經 Object Merge、Blast、Transform 和 Time Shift](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-05.png)

`object_merge1` 讀入角色，經 `blast1` 篩選後由 `transform1` 將 **Uniform Scale 設為 3**。這條線另分出 `geo_rest` 與 `geo_anim`，供後面建立曲線及把粒子帶回動畫角色。

### 03｜將角色表面轉成 SDF

![VDB from Polygons 從角色表面建立 surface 距離場](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-32-36.png)

`vdbfrompolygons1` 的 Voxel Size 為 `0.02`，啟用 Distance VDB `surface` 與 **Fill Interior**。這會把角色內部的 signed distance 值延伸到中心，供後面的梯度計算使用。這裡的 SDF 表面值是 `0`、內部為負值；它本身不是 `0–1` 的霧密度漸層。

### 04｜準備向量 VDB

![Convert VDB 將體素值類型改為 Vector Float](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-08.png)

`convertvdb1` 保持輸出為 VDB，並把 VDB Type 改為 **Vector Float**、Precision 設為 **32-bit**。此時只是把 scalar 值轉成向量型別；真正的方向向量在後面的 `vel_field` 才計算出來。

### 05｜將輸出場命名為 vel

![Name SOP 把 VDB primitive 的名稱設成 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-35-20.png)

`name1` 在 Primitive 層級把場命名為 `vel`。這個名稱讓下游以同名欄位讀取速度場；命名本身不會產生速度。

### 06｜梯度反向，形成指向角色內部的場

![Volume VOP 以 Volume Gradient、Normalize、Negate 輸出 vel](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-14.png)

`vel_field` 裡的 [Volume Gradient](../../vop/volume-gradient.md) 取 `surface` SDF 的梯度；SDF 在角色內部往表面數值增加，所以梯度朝外。經 `Normalize` 只保留方向，再用 `Negate` 翻成**朝內**的方向，寫入 `vel`。左側彩色線段是方向檢查畫面。

### 07｜用 Volume Trail 檢查場線

![Volume Trail 把角色表面的場線視覺化](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-40-54.png)

`pointsfromvolume1` 提供取樣點，`volumetrail1` 沿 `vel` 畫出軌跡。畫面中角色網格上疊著彩色短線，可用來確認場方向與覆蓋範圍；這些線是檢查用，並非最終粒子。

### 08｜從軀幹到四肢畫表面路徑

![Find Shortest Path 從上背一個起點連向四肢四個終點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-46-31.png)

`findshortestpath1` 以角色網格上的點作起終點：Start Points 顯示 `3725`，End Points 顯示 `2411 3255 6237 7081`。它沿網格邊找出從背部通往手腳的路徑；畫面也顯示 Point Number Attribute 為 `origpt`。這些點號屬於此版網格，改動拓樸後需重查。

### 09｜把路徑推向身體內部

![VDB Advect Points 讓表面曲線沿 vel 場往內移動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-47-34.png)

`vdbadvectpoints1` 接收曲線與 `vel_field`，使用 **Advection**，畫面顯示 Timestep `0.41`、Substeps `10`。它沿向內的速度場移動曲線點，讓原本在表面的線靠近身體中心。此節點對當前輸入做位移；只憑這張圖不能判定它本身有逐幀回饋模擬。

### 10｜平滑、重取樣並取得曲線方向

![Smooth、Resample 和 PolyFrame 整理曲線並輸出 N](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-48-03.png)

內移後依序經 `smooth2`、`resample1`、`polyframe2`，輸出 `OUT_Curve`。`polyframe2` 勾選 **Tangent Name** 並命名為 `N`，所以後續 POP 中讀到的 `N` 是沿引導曲線的切線方向；畫面中的藍線是整理後的曲線。

## 建立粒子來源與模擬

### 11｜選取四肢發射區並散點

![Scatter 在手腳的篩選區域產生發射點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-56-31.png)

另一條線從角色 `geo_rest` 出發，經 `group1`、`blast2` 留下手腳區域，再用 [Scatter](../../sop/scatter.md) 產生來源點。畫面顯示 **Force Total Count 12500**；這是散點目標數，最終保留數量仍受後續刪點影響。

### 12｜用 Noise 打散來源點

![Attribute VOP 用 Anti-Aliased Flow Noise 與門檻刪去部分點](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-17_23-59-06.png)

`attribvop1` 以時間驅動 [Anti-Aliased Flow Noise](../../vop/anti-aliased-flow-noise.md)，經 [Fit Range](../../vop/fit-range.md) 後與 `0.01` 比較；條件成立時，畫面中的 Snippet 執行 `removepoint(0, @ptnum)`。用途是把均勻散點打散成不規則的發射分布；Noise 的其他參數未在圖中完整顯示。

### 13｜保存靜止位置，送進 POP

![Rest SOP 位於發射點整理與 POP Network 之間](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-02-32.png)

來源點經 `rest1` 後進入 `popnet`。`rest` 可保存一組供後續取樣參考的位置；這批截圖未顯示它在 POP 內的具體接法，所以下一步只記錄能看到的輸入與力場。

### 14｜POP Force 讀入引導曲線

![POP Network 內 Geometry VOP 的第一個 SOP 輸入指向 OUT_Curve](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-03-53.png)

在 `popnet` 內，`pop_force` Geometry VOP 的 **Input 1** 設為 SOP Path，連向前面輸出的 `OUT_Curve`。因此 VOP 裡的點雲節點可以查詢曲線的位置與 `N`，用來決定粒子的主方向和旋轉方向。

### 15｜POP 力場總覽

![pop_force 的點雲、旋轉、Noise 和輸出分支總覽](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-30-58.png)

這張是 `pop_force` 的完整網路：左側讀取曲線點雲，中間組合前進、環繞與擾動，右側把合成結果接到 Geometry VOP 的 `P` 輸出。因整張截圖很寬，細節以接下來兩張放大的局部圖為準。

### 16｜沿曲線前進，同時繞曲線轉

![PC Open、PC Filter、Subtract、Cross 建立沿線和環繞方向](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-32-05.png)

[PC Open](../../vop/pc-open.md) 查詢附近曲線點，[PC Filter](../../vop/pc-filter.md) 分別取篩選後的 `P` 和 `N`。`P_粒子 − P_曲線` 得到粒子相對曲線的偏移方向；正規化後與曲線切線 `N` 做 **Cross**，得到繞著曲線的切向方向。另一支直接用 `N` 作沿線前進方向。再加入 Turbulence Noise、以 `age` 控制的一段位移，將各分支相加並接到 `P`。Cross 只提供方向；粒子怎麼移動還取決於各分支的倍率與逐幀求值。

### 17｜再加兩層 Curl Noise

![兩組不同尺度的 Curl Noise 疊加到粒子運動](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-33-12.png)

兩組 [Curl Noise](../../vop/curl-noise.md) 使用不同的空間與時間倍率，再加到前面的運動向量，打破規則環繞，讓肩膀、手臂及腿部周圍的粒子形成局部起伏。畫面可見兩支分別由 `P × 1`、`P × 2` 輸入；其餘看不清的 Noise 參數不在此記成固定值。

### 18｜跟隨動畫並計算輸出速度

![Point Deform、Trail 和 Attribute Delete 整理動畫粒子輸出](../../../assets/images/demon-character-orbiting-particles/Snipaste_2026-12-18_00-35-17.png)

POP 結果經 `retime1`，與靜止及動畫角色一起送進 `pointdeform1`，讓粒子隨角色動作變形。`trail1` 設為 **Compute Velocity**，勾選 **Match by Attribute**，以 `id` 對應不同幀的同一粒子，再計算速度；`attribdelete1` 清掉不需要的屬性，輸出至 `prt_velocities`。左側是目前截圖可見的粒子環繞效果。

## 待確認

- `rest1` 的屬性在 `pop_force` 內如何使用，以及 `age` 分支的實際映射範圍，這批畫面沒有完整顯示。
- `vdbadvectpoints1` 的 Velocity VDB 欄位在截圖中看似空白；若要確認實際選到哪個 VDB，需要節點參數近照或 `.hip` 檔。
- 本文依截圖解讀網路，尚未在 Houdini 重新執行；最終速度場、POP 動態與快取結果仍以原專案檔為準。
